from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node


def generate_launch_description():

    nav2_share = FindPackageShare('nav2_bringup')
    clawdrown_nav_share = FindPackageShare('clawdrown_navigation')
    slam_share = FindPackageShare('clawdrown_slam')

    params_file = PathJoinSubstitution([
        clawdrown_nav_share, 'config', 'nav2_params.yaml'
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
            'params_file': params_file,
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
            'params_file': params_file,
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

    return LaunchDescription([
        localization,
        navigation,
        relay,
    ])
