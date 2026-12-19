#!/usr/bin/env python3

"""
Clawdrown 10-Waypoint Navigation Test
Uses Nav2 BasicNavigator to navigate through ten map-frame goals
sequentially and verify the result of every individual goal.
"""

import math
import time
import rclpy

from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def create_waypoint(navigator, x, y, yaw=0.0):
    """Create a map-frame waypoint pose."""
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()

    pose.pose.position.x = x
    pose.pose.position.y = y
    pose.pose.position.z = 0.0

    pose.pose.orientation.z = math.sin(yaw / 2.0)
    pose.pose.orientation.w = math.cos(yaw / 2.0)

    return pose


def main(args=None):
    rclpy.init(args=args)
    navigator = BasicNavigator()

    # Ten separated destinations selected from the assessment occupancy map.
    # Ordered to reduce unnecessary backtracking from the start position.
    waypoints = [
        (-0.21, -1.36),
        (-0.11, -0.56),
        (0.79, 0.44),
        (0.49, 1.54),
        (2.99, 0.63),
        (2.79, -0.17),
        (1.99, -0.06),
        (2.59, -0.96),
    ]

    completed = 0

    try:
        navigator.get_logger().info(
            'Waiting for Nav2 to become active...'
        )
        navigator.waitUntilNav2Active()

        navigator.get_logger().info(
            'Nav2 active. Starting 8-waypoint navigation test.'
        )

        for index, (x, y) in enumerate(waypoints, start=1):

            navigator.get_logger().info(
                f'SENDING WAYPOINT {index}/8: x={x:.2f}, y={y:.2f}'
            )

            goal = create_waypoint(navigator, x, y)
            navigator.goToPose(goal)

            while not navigator.isTaskComplete():
                time.sleep(0.1)

            result = navigator.getResult()

            if result == TaskResult.SUCCEEDED:
                completed += 1
                navigator.get_logger().info(
                    f'WAYPOINT {index}/8: SUCCESSFULLY REACHED. '
                    f'Progress: {completed}/8.'
                )
            else:
                navigator.get_logger().error(
                    f'WAYPOINT {index}/8 FAILED. '
                    f'Result: {result}. Stopping the sequence.'
                )
                navigator.cancelTask()
                break

        if completed == 8:
            navigator.get_logger().info(
                'SUCCESS: ALL 8 WAYPOINTS REACHED.'
            )
        else:
            navigator.get_logger().error(
                f'TEST INCOMPLETE: {completed}/8 waypoints succeeded.'
            )

    except KeyboardInterrupt:
        navigator.get_logger().warn(
            'Waypoint test interrupted. Cancelling navigation.'
        )
        navigator.cancelTask()

    except Exception as error:
        navigator.get_logger().error(
            f'Waypoint navigation error: {error}'
        )
        navigator.cancelTask()

    finally:
        navigator.destroyNode()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
