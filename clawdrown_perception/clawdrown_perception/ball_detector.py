#!/usr/bin/env python3

import rclpy
import cv2
import numpy as np

from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data

from sensor_msgs.msg import Image, CameraInfo
from geometry_msgs.msg import PointStamped
from cv_bridge import CvBridge


class BallDetector(Node):

    def __init__(self):
        super().__init__('ball_detector')

        self.bridge = CvBridge()

        self.rgb_image = None
        self.depth_image = None
        self.camera_info = None

        self.last_detection_log = {}

        self.rgb_sub = self.create_subscription(
            Image,
            '/clawdrown/camera/image',
            self.rgb_callback,
            qos_profile_sensor_data
        )

        self.depth_sub = self.create_subscription(
            Image,
            '/clawdrown/camera/depth_image',
            self.depth_callback,
            qos_profile_sensor_data
        )

        self.info_sub = self.create_subscription(
            CameraInfo,
            '/clawdrown/camera/camera_info',
            self.info_callback,
            qos_profile_sensor_data
        )

        self.object_publishers = {
            'red_ball': self.create_publisher(
                PointStamped,
                '/clawdrown/ball_position', 10
            ),
            'blue_sphere': self.create_publisher(
                PointStamped,
                '/clawdrown/blue_sphere_position', 10
            ),
            'green_cylinder': self.create_publisher(
                PointStamped,
                '/clawdrown/green_cylinder_position', 10
            )
        }

        self.colours = {
            'red_ball': [
                ((0, 100, 70), (10, 255, 255)),
                ((170, 100, 70), (180, 255, 255))
            ],
            'blue_sphere': [
                ((95, 80, 50), (135, 255, 255))
            ],
            'green_cylinder': [
                ((35, 70, 50), (90, 255, 255))
            ]
        }

        self.get_logger().info(
            'Clawdrown RGB-D Object Detector started.'
        )

    def rgb_callback(self, msg):
        try:
            self.rgb_image = self.bridge.imgmsg_to_cv2(
                msg, desired_encoding='bgr8'
            )
            self.detect_objects()
        except Exception as error:
            self.get_logger().error(
                f'RGB processing error: {error}'
            )

    def depth_callback(self, msg):
        try:
            self.depth_image = self.bridge.imgmsg_to_cv2(
                msg, desired_encoding='passthrough'
            )
            self.detect_objects()
        except Exception as error:
            self.get_logger().error(
                f'Depth processing error: {error}'
            )

    def info_callback(self, msg):
        self.camera_info = msg

    def detect_objects(self):

        if (self.rgb_image is None or
                self.depth_image is None or
                self.camera_info is None):
            return

        rgb = self.rgb_image
        depth = self.depth_image

        if depth.ndim != 2 or depth.shape != rgb.shape[:2]:
            return

        hsv = cv2.cvtColor(rgb, cv2.COLOR_BGR2HSV)
        kernel = np.ones((5, 5), np.uint8)

        fx = self.camera_info.k[0]
        fy = self.camera_info.k[4]
        cx = self.camera_info.k[2]
        cy = self.camera_info.k[5]

        if fx == 0 or fy == 0:
            return

        for object_name, ranges in self.colours.items():

            mask = np.zeros(hsv.shape[:2], dtype=np.uint8)

            for lower, upper in ranges:
                colour_mask = cv2.inRange(
                    hsv,
                    np.array(lower, dtype=np.uint8),
                    np.array(upper, dtype=np.uint8)
                )
                mask = cv2.bitwise_or(mask, colour_mask)

            mask = cv2.morphologyEx(
                mask, cv2.MORPH_OPEN, kernel
            )
            mask = cv2.morphologyEx(
                mask, cv2.MORPH_CLOSE, kernel
            )

            contours, _ = cv2.findContours(
                mask,
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE
            )

            valid_contours = [
                c for c in contours
                if cv2.contourArea(c) >= 35
            ]

            if not valid_contours:
                continue

            contour = max(
                valid_contours,
                key=cv2.contourArea
            )

            moments = cv2.moments(contour)

            if moments['m00'] == 0:
                continue

            u = int(moments['m10'] / moments['m00'])
            v = int(moments['m01'] / moments['m00'])

            # Extract depth pixels belonging to the detected object.
            x, y, w, h = cv2.boundingRect(contour)

            roi_depth = depth[y:y+h, x:x+w]
            roi_mask = np.zeros((h, w), dtype=np.uint8)

            local_contour = contour.copy()
            local_contour[:, :, 0] -= x
            local_contour[:, :, 1] -= y

            cv2.drawContours(
                roi_mask, [local_contour], -1, 255, -1
            )

            values = roi_depth[roi_mask > 0].astype(np.float32)

            if depth.dtype == np.uint16:
                values /= 1000.0

            valid = values[
                np.isfinite(values) &
                (values >= 0.10) &
                (values <= 5.0)
            ]

            if valid.size == 0:
                continue

            z = float(np.median(valid))

            X = (u - cx) * z / fx
            Y = (v - cy) * z / fy

            point = PointStamped()
            point.header.stamp = self.get_clock().now().to_msg()
            point.header.frame_id = 'camera_optical_frame'

            point.point.x = float(X)
            point.point.y = float(Y)
            point.point.z = float(z)

            self.object_publishers[object_name].publish(point)

            self.get_logger().info(
                f'{object_name}: '
                f'x={X:.3f}, y={Y:.3f}, z={z:.3f} m '
                f'| valid depth pixels={valid.size}'
            )


def main(args=None):

    rclpy.init(args=args)
    node = BallDetector()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
