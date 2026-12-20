from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    AppendEnvironmentVariable,
    SetEnvironmentVariable,
    TimerAction,
    OpaqueFunction,
    ExecuteProcess,
)
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import (
    LaunchConfiguration,
    PathJoinSubstitution,
    PythonExpression,
)
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


VALID_MODES = (
    'urdf',
    'teleop',
    'slam',
    'navigation',
    'perception',
    'mission',
)


def validate_mode(context):
    mode = LaunchConfiguration('mode').perform(context).lower()
    if mode not in VALID_MODES:
        raise RuntimeError(
            f"Invalid mode '{mode}'. Choose one of: "
            + ', '.join(VALID_MODES)
        )
    return []


def mode_is(*modes):
    expression = []
    for index, mode in enumerate(modes):
        if index:
            expression.append(' or ')
        expression.extend([
            "'", LaunchConfiguration('mode'), f"' == '{mode}'"
        ])
    return IfCondition(PythonExpression(expression))

def generate_launch_description():
    mode_arg = DeclareLaunchArgument(
        'mode',
        default_value='urdf',
        description='urdf, teleop, slam, navigation, perception or mission'
    )

    render_arg = DeclareLaunchArgument(
        'render_engine',
        default_value='ogre',
        description='Gazebo rendering engine'
    )

    use_sim_time_arg = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true'
    )

    description_share = FindPackageShare('clawdrown_description')
    gazebo_share = FindPackageShare('clawdrown_gazebo')
    navigation_share = FindPackageShare('clawdrown_navigation')
    perception_share = FindPackageShare('clawdrown_perception')
    slam_share = FindPackageShare('clawdrown_slam')
    nav2_share = FindPackageShare('nav2_bringup')
    bringup_share = FindPackageShare('clawdrown_bringup')

    # Gazebo resources and software rendering.
    resource_path = AppendEnvironmentVariable(
        name='GZ_SIM_RESOURCE_PATH',
        value=description_share,
        separator=':'
    )

    software_rendering = SetEnvironmentVariable(
        name='LIBGL_ALWAYS_SOFTWARE',
        value='1'
    )

    # Start exactly one Gazebo world, robot, bridge and controller setup.
    # Object spawning is delegated to the existing Gazebo launch.
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                gazebo_share,
                'launch',
                'clawdrown_gazebo.launch.py'
            ])
        ),
        launch_arguments={
            'render_engine': LaunchConfiguration('render_engine'),
            'spawn_objects': PythonExpression(["'", LaunchConfiguration('mode'), "' != 'slam'"]),
        }.items()
    )

    # RGB-D camera bridge: perception and mission only.
    camera_bridge = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                perception_share,
                'launch',
                'camera_bridge.launch.py'
            ])
        ),
        condition=mode_is('perception', 'mission')
    )

    camera_bridge_delayed = TimerAction(
        period=8.0,
        actions=[camera_bridge]
    )

    # Object detector: perception and mission only.
    detector = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                perception_share,
                'launch',
                'perception.launch.py'
            ])
        ),
        condition=mode_is('perception', 'mission')
    )

    detector_delayed = TimerAction(
        period=12.0,
        actions=[detector]
    )

    # SLAM Toolbox: mapping mode only.
    slam_toolbox_share = FindPackageShare('slam_toolbox')

    slam = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                slam_toolbox_share,
                'launch',
                'online_async_launch.py'
            ])
        ),
        launch_arguments={
            'use_sim_time': LaunchConfiguration('use_sim_time'),
            'slam_params_file': PathJoinSubstitution([
                slam_share, 'config', 'slam_toolbox.yaml'
            ]),
        }.items(),
        condition=mode_is('slam')
    )

    # Nav2 and AMCL: navigation and full mission modes.
    navigation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                navigation_share,
                'launch',
                'navigation_bringup.launch.py'
            ])
        ),
        condition=mode_is('navigation', 'mission')
    )

    navigation_delayed = TimerAction(
        period=18.0,
        actions=[navigation]
    )

    # Set the robot's known starting pose after Nav2 has started.
    initial_pose = ExecuteProcess(
        cmd=[
            'ros2', 'topic', 'pub',
            '--once',
            '--wait-matching-subscriptions',
            '/initialpose',
            'geometry_msgs/msg/PoseWithCovarianceStamped',
            (
                "{header: {frame_id: 'map'}, "
                "pose: {pose: {position: {x: 0.0, y: -2.6, z: 0.0}, "
                "orientation: {z: 0.7071, w: 0.7071}}, "
                "covariance: [0.25, 0.0, 0.0, 0.0, 0.0, 0.0, "
                "0.0, 0.25, 0.0, 0.0, 0.0, 0.0, "
                "0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "
                "0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "
                "0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "
                "0.0, 0.0, 0.0, 0.0, 0.0, 0.0685]}}"
            )
        ],
        output='screen',
        condition=mode_is('navigation', 'mission')
    )

    initial_pose_delayed = TimerAction(
        period=35.0,
        actions=[initial_pose]
    )

    # RViz: robot model view.
    urdf_rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=[
            '-d',
            PathJoinSubstitution([
                bringup_share, 'rviz', 'urdf_view.rviz'
            ])
        ],
        parameters=[
            {'use_sim_time': LaunchConfiguration('use_sim_time')}
        ],
        condition=mode_is('urdf', 'teleop', 'perception')
    )

    # RViz: live SLAM mapping.
    slam_rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=[
            '-d',
            PathJoinSubstitution([
                bringup_share, 'rviz', 'slam_view.rviz'
            ])
        ],
        parameters=[
            {'use_sim_time': LaunchConfiguration('use_sim_time')}
        ],
        condition=mode_is('slam')
    )

    # RViz: Nav2 / AMCL.
    nav_rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=[
            '-d',
            PathJoinSubstitution([
                nav2_share, 'rviz', 'nav2_default_view.rviz'
            ])
        ],
        parameters=[
            {'use_sim_time': LaunchConfiguration('use_sim_time')}
        ],
        condition=mode_is('navigation', 'mission')
    )



    # Automatically open the live camera viewer in perception and mission modes.
    camera_viewer = Node(
        package='rqt_image_view',
        executable='rqt_image_view',
        name='clawdrown_camera_view',
        output='screen',
        condition=IfCondition(
            PythonExpression([
                "'", LaunchConfiguration('mode'), "' in ['perception', 'mission']"
            ])
        ),
    )

    return LaunchDescription([
        camera_viewer,
        mode_arg,
        render_arg,
        use_sim_time_arg,
        OpaqueFunction(function=validate_mode),

        resource_path,
        software_rendering,

        gazebo,

        camera_bridge_delayed,
        detector_delayed,

        slam,
        navigation_delayed,
        initial_pose_delayed,

        urdf_rviz,
        slam_rviz,
    ])
