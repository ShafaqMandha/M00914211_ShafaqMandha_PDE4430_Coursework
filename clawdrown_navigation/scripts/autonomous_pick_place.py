#!/usr/bin/env python3

import math
import time

import rclpy
from rclpy.duration import Duration
from rclpy.time import Time

from geometry_msgs.msg import PoseStamped, PointStamped, TwistStamped
from std_msgs.msg import Float64MultiArray

from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from tf2_ros import Buffer, TransformListener


# All recorded waypoints are treated as ODOM coordinates.
# All three objects share the same drop location.
#
# RED BALL:
# Uses the supplied Clawdrown approach pose and predefined
# pickup waypoint. Camera confirmation is bypassed for red.
#
# GREEN CYLINDER and BLUE BALL:
# Require fresh RGB-D detections.

OBJECTS = [
    {
        "name": "RED BALL",
        "topic": "/clawdrown/ball_position",
        "approach": (-1.2365784589, -1.9547079788, 2.6865946274),
        "pick": (0.2376, 2.0565, 1.456),
        "require_detection": False,
    },
    {
        "name": "GREEN CYLINDER",
        "topic": "/clawdrown/green_cylinder_position",
        "approach": (-0.1667245, 5.1322815, 1.088),
        "pick": (0.0189786, 5.4865616, 1.088),
        "require_detection": True,
    },
    {
        "name": "BLUE BALL",
        "topic": "/clawdrown/blue_sphere_position",
        "approach": (2.8205424, 2.6533869, -0.520),
        "pick": (3.0739455, 2.5082979, -0.520),
        "require_detection": True,
    },
]

# All objects use this same drop waypoint.
DROP = (3.9500000, 0.0000000, 0.0)


class AutonomousPickPlace(BasicNavigator):

    def __init__(self):
        super().__init__(node_name="autonomous_pick_place")

        self.declare_parameter("open_position", -0.5)
        self.declare_parameter("close_position", 0.5)
        self.declare_parameter("detection_timeout", 15.0)
        self.declare_parameter("require_detection", True)

        self.open_position = float(
            self.get_parameter("open_position").value
        )
        self.close_position = float(
            self.get_parameter("close_position").value
        )
        self.detection_timeout = float(
            self.get_parameter("detection_timeout").value
        )
        self.require_detection = bool(
            self.get_parameter("require_detection").value
        )

        self.gripper_pub = self.create_publisher(
            Float64MultiArray,
            "/gripper_controller/commands",
            10
        )

        # Direct zero-velocity publisher for ensuring the robot
        # is stopped before operating the gripper.
        self.stop_pub = self.create_publisher(
            TwistStamped,
            "/diff_drive_controller/cmd_vel",
            10
        )

        self.detections = {}

        for obj in OBJECTS:
            topic = obj["topic"]
            self.create_subscription(
                PointStamped,
                topic,
                lambda msg, key=topic: self.detection_callback(key, msg),
                10
            )

        self.tf_buffer = Buffer()
        self.tf_node = rclpy.create_node("pick_place_tf_listener")
        self.tf_listener = TransformListener(
            self.tf_buffer,
            self.tf_node,
            spin_thread=True
        )

    def detection_callback(self, topic, msg):
        self.detections[topic] = (
            time.monotonic(),
            msg.point.x,
            msg.point.y,
            msg.point.z
        )

    def stop_robot(self):
        """Publish zero velocity and allow the robot to settle."""

        self.get_logger().info(
            "STOPPING ROBOT before gripper operation..."
        )

        for _ in range(5):
            msg = TwistStamped()
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.header.frame_id = "base_footprint"

            msg.twist.linear.x = 0.0
            msg.twist.linear.y = 0.0
            msg.twist.linear.z = 0.0
            msg.twist.angular.x = 0.0
            msg.twist.angular.y = 0.0
            msg.twist.angular.z = 0.0

            self.stop_pub.publish(msg)
            time.sleep(0.1)

        time.sleep(0.5)

        self.get_logger().info("Robot stopped.")

    def wait_for_detection(self, obj):
        topic = obj["topic"]

        if (
            not self.require_detection
            or not obj.get("require_detection", True)
        ):
            self.get_logger().warning(
                f"Camera detection bypassed for {obj['name']}. "
                "Using its predefined pickup waypoint."
            )
            return True

        self.get_logger().info(
            f"Waiting for camera detection: {obj['name']}"
        )

        deadline = time.monotonic() + self.detection_timeout

        while rclpy.ok() and time.monotonic() < deadline:
            rclpy.spin_once(self, timeout_sec=0.1)

            if topic in self.detections:
                detection = self.detections[topic]
                age = time.monotonic() - detection[0]

                if age < 2.0:
                    self.get_logger().info(
                        f"{obj['name']} detected. "
                        f"Camera position: "
                        f"x={detection[1]:.3f}, "
                        f"y={detection[2]:.3f}, "
                        f"z={detection[3]:.3f}"
                    )
                    return True

        self.get_logger().error(
            f"No fresh detection for {obj['name']}. "
            "Pickup cancelled for safety."
        )
        return False

    def get_map_transform(self):
        self.get_logger().info(
            "Waiting for map-to-odom transform..."
        )

        deadline = time.monotonic() + 20.0

        while rclpy.ok() and time.monotonic() < deadline:
            try:
                return self.tf_buffer.lookup_transform(
                    "map",
                    "odom",
                    Time(),
                    timeout=Duration(seconds=1.0)
                )
            except Exception:
                time.sleep(0.2)

        raise RuntimeError(
            "map -> odom transform unavailable. "
            "Check AMCL localization and the Nav2 map."
        )

    @staticmethod
    def transform_waypoint(x, y, yaw, transform):
        t = transform.transform.translation
        q = transform.transform.rotation

        tf_yaw = math.atan2(
            2.0 * (q.w * q.z + q.x * q.y),
            1.0 - 2.0 * (q.y * q.y + q.z * q.z)
        )

        map_x = t.x + math.cos(tf_yaw) * x - math.sin(tf_yaw) * y
        map_y = t.y + math.sin(tf_yaw) * x + math.cos(tf_yaw) * y
        map_yaw = tf_yaw + yaw

        return map_x, map_y, map_yaw

    def make_goal(self, waypoint, transform):
        x, y, yaw = self.transform_waypoint(
            waypoint[0],
            waypoint[1],
            waypoint[2],
            transform
        )

        goal = PoseStamped()
        goal.header.frame_id = "map"
        goal.header.stamp = self.get_clock().now().to_msg()

        goal.pose.position.x = x
        goal.pose.position.y = y
        goal.pose.position.z = 0.0

        goal.pose.orientation.z = math.sin(yaw / 2.0)
        goal.pose.orientation.w = math.cos(yaw / 2.0)

        return goal

    def navigate(self, name, waypoint, transform):
        goal = self.make_goal(waypoint, transform)

        self.get_logger().info(
            f"Navigating to {name}: "
            f"map x={goal.pose.position.x:.3f}, "
            f"y={goal.pose.position.y:.3f}"
        )

        self.goToPose(goal)

        while rclpy.ok() and not self.isTaskComplete():
            time.sleep(0.1)

        result = self.getResult()

        if result != TaskResult.SUCCEEDED:
            self.get_logger().error(
                f"Navigation failed at {name}: {result}"
            )
            self.stop_robot()
            return False

        # Explicitly stop before any subsequent gripper operation.
        self.stop_robot()

        self.get_logger().info(
            f"Reached and stopped at {name}."
        )
        return True

    def command_gripper(self, position, label):
        # Safety: never operate the gripper while the robot is moving.
        self.stop_robot()

        msg = Float64MultiArray()
        msg.data = [float(position)]

        self.gripper_pub.publish(msg)

        self.get_logger().info(
            f"Gripper command: {label} ({position:.2f})"
        )

        # Allow the gripper time to move before the next action.
        time.sleep(1.5)

    def run_mission(self):
        self.get_logger().info(
            "Waiting for Nav2 to become active..."
        )

        self.waitUntilNav2Active()

        transform = self.get_map_transform()

        self.get_logger().info(
            "Map-to-odom transform acquired. "
            "Starting autonomous pick-and-place."
        )

        for obj in OBJECTS:

            self.get_logger().info(
                f"========== {obj['name']} =========="
            )

            # 1. Navigate to the approach position.
            if not self.navigate(
                obj["name"] + " approach",
                obj["approach"],
                transform
            ):
                return False

            # 2. Robot is stopped. Open the gripper.
            self.command_gripper(
                self.open_position,
                "OPEN"
            )

            # 3. Confirm detection where required.
            if not self.wait_for_detection(obj):
                return False

            # 4. Navigate to the pickup position.
            if not self.navigate(
                obj["name"] + " pick",
                obj["pick"],
                transform
            ):
                return False

            # 5. Robot is stopped. Close the gripper.
            self.command_gripper(
                self.close_position,
                "CLOSE"
            )

            # 6. Navigate to the shared drop position.
            if not self.navigate(
                "SHARED DROP",
                DROP,
                transform
            ):
                return False

            # 7. Robot is stopped. Release the object.
            self.command_gripper(
                self.open_position,
                "RELEASE"
            )

            self.get_logger().info(
                f"{obj['name']} sequence completed."
            )

        self.get_logger().info(
            "ALL THREE OBJECT SEQUENCES COMPLETED."
        )
        return True


def main():
    rclpy.init()

    navigator = AutonomousPickPlace()

    try:
        success = navigator.run_mission()

        if success:
            navigator.get_logger().info("MISSION FINISHED.")
        else:
            navigator.get_logger().error(
                "MISSION STOPPED. Check the reported failure."
            )

    except KeyboardInterrupt:
        navigator.cancelTask()
        navigator.stop_robot()
        navigator.get_logger().warning(
            "Mission manually interrupted."
        )

    except Exception as exc:
        navigator.get_logger().error(
            f"Mission error: {exc}"
        )

    finally:
        navigator.destroy_node()
        navigator.tf_node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
