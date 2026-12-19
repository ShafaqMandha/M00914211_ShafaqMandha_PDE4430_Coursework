from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([
        Node(
            package='clawdrown_perception',
            executable='ball_detector',
            name='ball_detector',
            output='screen'
        )
    ])
