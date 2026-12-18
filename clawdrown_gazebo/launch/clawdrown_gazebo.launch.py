from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    RegisterEventHandler
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution

from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    render_engine_arg = DeclareLaunchArgument(
        'render_engine', default_value='ogre2'
    )
    spawn_objects_arg = DeclareLaunchArgument(
        'spawn_objects', default_value='true'
    )

    # Include the professor's assessment world
    world = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('assessment_bay'),
                'launch',
                'assessment_bay.launch.py'
            ])
        ),
        launch_arguments={
            'render_engine': LaunchConfiguration('render_engine'),
            'spawn_objects': LaunchConfiguration('spawn_objects')
        }.items()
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
        ],
        output='screen'
    )

    # Start controllers after the robot spawn process exits
    controllers = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('clawdrown_control'),
                'launch',
                'controllers.launch.py'
            ])
        )
    )

    controller_event = RegisterEventHandler(
        OnProcessExit(
            target_action=spawn,
            on_exit=[controllers]
        )
    )

    # Bridge simulation clock and LiDAR
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/clawdrown/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan'
        ],
        output='screen'
    )

    return LaunchDescription([
        render_engine_arg,
        spawn_objects_arg,
        world,
        rsp,
        bridge,
        controller_event,
        spawn
    ])

