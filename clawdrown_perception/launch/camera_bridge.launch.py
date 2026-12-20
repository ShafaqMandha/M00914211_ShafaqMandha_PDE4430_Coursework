from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    camera_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='clawdrown_camera_bridge',
        arguments=[
            '/clawdrown/camera/image@sensor_msgs/msg/Image[gz.msgs.Image',
            '/clawdrown/camera/depth_image@sensor_msgs/msg/Image[gz.msgs.Image',
            '/clawdrown/camera/camera_info@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo',
        ],
        output='screen'
    )

    return LaunchDescription([
        camera_bridge
    ])
