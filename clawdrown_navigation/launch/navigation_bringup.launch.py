from launch import LaunchDescription
from launch.actions import (
    IncludeLaunchDescription,
    TimerAction,
    ExecuteProcess,
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node


def generate_launch_description():

    nav2_share = FindPackageShare('nav2_bringup')
    nav_share = FindPackageShare('clawdrown_navigation')
    slam_share = FindPackageShare('clawdrown_slam')
    bringup_share = FindPackageShare('clawdrown_bringup')

    params = PathJoinSubstitution([
        nav_share, 'config', 'nav2_params.yaml'
    ])

    map_file = PathJoinSubstitution([
        slam_share, 'maps', 'assessment_bay_final.yaml'
    ])

    localization = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                nav2_share, 'launch', 'localization_launch.py'
            ])
        ),
        launch_arguments={
            'map': map_file,
            'params_file': params,
            'use_sim_time': 'True',
            'autostart': 'True',
        }.items()
    )

    navigation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                nav2_share, 'launch', 'navigation_launch.py'
            ])
        ),
        launch_arguments={
            'params_file': params,
            'use_sim_time': 'True',
            'autostart': 'True',
        }.items()
    )

    relay = Node(
        package='clawdrown_navigation',
        executable='cmd_vel_relay.py',
        name='cmd_vel_relay',
        output='screen',
        parameters=[{'use_sim_time': True}]
    )

    # Publish the known Gazebo spawn pose after AMCL has started.
    initial_pose = ExecuteProcess(
        cmd=[
            'ros2', 'topic', 'pub', '-1', '-w', '1',
            '/initialpose',
            'geometry_msgs/msg/PoseWithCovarianceStamped',
            "{header: {frame_id: 'map'}, pose: {pose: {position: {x: 0.0, y: -2.6, z: 0.0}, orientation: {z: 0.7071, w: 0.7071}}, covariance: [0.25, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.25, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0685]}}"
        ],
        output='screen'
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='navigation_rviz',
        output='screen',
        arguments=[
            '-d',
            PathJoinSubstitution([
                bringup_share, 'rviz', 'navigation_view.rviz'
            ])
        ],
        parameters=[{'use_sim_time': True}]
    )

    return LaunchDescription([
        localization,
        navigation,
        relay,
        TimerAction(period=12.0, actions=[initial_pose]),
        TimerAction(period=16.0, actions=[rviz]),
    ])
