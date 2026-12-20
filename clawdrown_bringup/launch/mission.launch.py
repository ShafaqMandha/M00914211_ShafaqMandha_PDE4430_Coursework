from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction, AppendEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    description_share = FindPackageShare('clawdrown_description')
    gazebo_share = FindPackageShare('clawdrown_gazebo')
    nav_share = FindPackageShare('clawdrown_navigation')
    slam_share = FindPackageShare('clawdrown_slam')
    bringup_share = FindPackageShare('clawdrown_bringup')
    perception_share = FindPackageShare('clawdrown_perception')
    nav2_share = FindPackageShare('nav2_bringup')

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                gazebo_share, 'launch', 'clawdrown_gazebo.launch.py'
            ])
        ),
        launch_arguments={
            'render_engine': 'ogre2',
            'spawn_objects': 'true',
        }.items()
    )

    camera_bridge = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                perception_share, 'launch', 'camera_bridge.launch.py'
            ])
        )
    )

    detector = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                perception_share, 'launch', 'perception.launch.py'
            ])
        )
    )

    params_file = PathJoinSubstitution([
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

    cmd_vel_relay = Node(
        package='clawdrown_navigation',
        executable='cmd_vel_relay.py',
        name='cmd_vel_relay',
        output='screen',
        parameters=[{'use_sim_time': True}],
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='clawdrown_navigation_rviz',
        arguments=[
            '-d',
            PathJoinSubstitution([
                bringup_share, 'rviz', 'navigation_view.rviz'
            ])
        ],
        parameters=[{'use_sim_time': True}],
        output='screen',
    )

    camera_viewer = Node(
        package='rqt_image_view',
        executable='rqt_image_view',
        name='clawdrown_camera_view',
        output='screen',
    )

    return LaunchDescription([
        AppendEnvironmentVariable(
            'GZ_SIM_RESOURCE_PATH',
            description_share,
            separator=':',
        ),

        # Stage 1: Gazebo and assessment objects.
        gazebo,

        # Stage 2: Camera and perception.
        TimerAction(period=8.0, actions=[camera_bridge]),
        TimerAction(period=12.0, actions=[detector]),
        TimerAction(period=15.0, actions=[camera_viewer]),

        # Stage 3: Saved map, localisation and Nav2.
        TimerAction(period=18.0, actions=[
            localization,
            navigation,
            cmd_vel_relay,
        ]),

        # Stage 4: RViz for manual localisation.
        TimerAction(period=25.0, actions=[rviz]),
    ])
