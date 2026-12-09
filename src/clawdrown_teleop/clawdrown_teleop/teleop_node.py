#!/usr/bin/env python3

import sys
import select
import termios
import tty

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped
from std_msgs.msg import Float64MultiArray


HELP = """
========== CLAWDROWN TELEOPERATION ==========

              W : Forward
       A : Left   D : Right
              X : Reverse

S : Stop

Q : Increase speed by 10%
Z : Decrease speed by 10%

1 : Reset gripper
2 : Open gripper
3 : Close gripper

CTRL+C : Exit
=============================================
"""


class ClawdrownTeleop(Node):

    def __init__(self):
        super().__init__('clawdrown_teleop')

        self.declare_parameter('linear_speed', 0.20)
        self.declare_parameter('angular_speed', 0.80)
        self.declare_parameter('gripper_open_position', 0.30)
        self.declare_parameter('gripper_close_position', -0.30)

        self.linear_speed = float(self.get_parameter('linear_speed').value)
        self.angular_speed = float(self.get_parameter('angular_speed').value)
        self.open_position = float(self.get_parameter('gripper_open_position').value)
        self.close_position = float(self.get_parameter('gripper_close_position').value)

        self.drive_pub = self.create_publisher(
            TwistStamped, '/diff_drive_controller/cmd_vel', 10)
        self.gripper_pub = self.create_publisher(
            Float64MultiArray, '/gripper_controller/commands', 10)

        self.get_logger().info('Clawdrown Teleoperation Ready')

    def drive(self, linear=0.0, angular=0.0):
        msg = TwistStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'base_footprint'
        msg.twist.linear.x = linear
        msg.twist.angular.z = angular
        self.drive_pub.publish(msg)

    def gripper(self, position):
        msg = Float64MultiArray()
        msg.data = [position]
        self.gripper_pub.publish(msg)

    def handle_key(self, key):
        if key == 'w':
            self.drive(self.linear_speed, 0.0)
            print('Forward')
        elif key == 'x':
            self.drive(-self.linear_speed, 0.0)
            print('Reverse')
        elif key == 'a':
            self.drive(0.0, self.angular_speed)
            print('Rotate left')
        elif key == 'd':
            self.drive(0.0, -self.angular_speed)
            print('Rotate right')
        elif key == 's':
            self.drive()
            print('STOP')
        elif key == 'q':
            self.linear_speed = min(self.linear_speed * 1.1, 0.50)
            self.angular_speed = min(self.angular_speed * 1.1, 1.50)
            print(f'Speed: {self.linear_speed:.2f}, {self.angular_speed:.2f}')
        elif key == 'z':
            self.linear_speed = max(self.linear_speed * 0.9, 0.05)
            self.angular_speed = max(self.angular_speed * 0.9, 0.10)
            print(f'Speed: {self.linear_speed:.2f}, {self.angular_speed:.2f}')
        elif key == '1':
            self.gripper(0.0)
            print('Gripper: neutral')
        elif key == '2':
            self.gripper(self.open_position)
            print('Gripper: open preset')
        elif key == '3':
            self.gripper(self.close_position)
            print('Gripper: close preset')

    def shutdown(self):
        self.drive()
        self.get_logger().info('Stopping Clawdrown teleoperation')


def main(args=None):
    rclpy.init(args=args)
    node = ClawdrownTeleop()
    settings = termios.tcgetattr(sys.stdin)

    print(HELP)

    try:
        tty.setraw(sys.stdin.fileno())

        while rclpy.ok():
            ready, _, _ = select.select([sys.stdin], [], [], 0.1)
            if ready:
                key = sys.stdin.read(1).lower()
                if key == '\x03':
                    break
                node.handle_key(key)
            rclpy.spin_once(node, timeout_sec=0.0)

    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        node.shutdown()
        rclpy.spin_once(node, timeout_sec=0.1)
        node.destroy_node()
        rclpy.shutdown()
        print('\\nClawdrown teleoperation closed.')


if __name__ == '__main__':
    main()
