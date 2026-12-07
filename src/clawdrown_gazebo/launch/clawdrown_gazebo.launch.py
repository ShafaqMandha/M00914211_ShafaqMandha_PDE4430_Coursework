
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, PathJoinSubstitution

from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    # Include the professor's assessment world
    world = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('assessment_bay'),
                'launch',
                'assessment_bay.launch.py'
            ])
        )
    )

    # Locate Clawdrown's Xacro file
    urdf = PathJoinSubstitution([
        FindPackageShare('clawdrown_description'),
        'urdf',
        'clawdrown.urdf.xacro'
    ])

    # Generate the robot description
    robot_description = ParameterValue(
        Command(['xacro ', urdf]),
        value_type=str
    )

    # Publish robot description and TF
    rsp = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description,
            'use_sim_time': True
        }]
    )

    # Spawn Clawdrown on the assessment start pad
    spawn = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'clawdrown',
            '-x', '0.0',
            '-y', '-2.6',
            '-z', '0.05',
            '-Y', '1.5708'
        ]
    )

    # Bridge the Gazebo simulation clock to ROS 2
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'
        ]
    )

    return LaunchDescription([
        world,
        rsp,
        spawn,
        bridge
    ])
