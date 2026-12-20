# Clawdrown — PDE4430 Mobile Robotics Coursework

A ROS 2 Jazzy mobile robotics project implementing a simulated four-wheel
mobile robot with a parallel gripper, LiDAR, RGB-D camera, teleoperation,
SLAM, autonomous navigation and camera-based object detection.

The project is developed for the **PDE4430 Mobile Robotics coursework**
at Middlesex University Dubai.

<p align="center">
  <strong>URDF → Gazebo → RViz → ros2_control → Teleoperation → SLAM → Nav2 → Object Detection → Pick and Place</strong>
</p>

---

## Table of contents

- [Project overview](#project-overview)
- [Coursework information](#coursework-information)
- [System requirements](#system-requirements)
- [Repository structure](#repository-structure)
- [Robot hardware and sensors](#robot-hardware-and-sensors)
- [Installation](#installation)
- [Running the project](#running-the-project)
- [ROS 2 architecture](#ros-2-architecture)
- [TF frame structure](#tf-frame-structure)
- [Topics and interfaces](#topics-and-interfaces)
- [Coursework worksheet mapping](#coursework-worksheet-mapping)
- [Verification and testing evidence](#verification-and-testing-evidence)
- [Troubleshooting](#troubleshooting)
- [Known operational notes](#known-operational-notes)
- [Acknowledgements](#acknowledgements)
- [License](#license)

---

## Project overview

Clawdrown is a simulated mobile manipulation robot developed using ROS 2
Jazzy and Gazebo Harmonic. The repository brings together robot modelling,
simulation, low-level control, teleoperation, mapping, localization,
navigation and RGB-D object perception.

The robot is designed to operate in the PDE4430 assessment environment.
Its simulated configuration includes:

- A four-wheel mobile base.
- Differential-drive velocity control.
- A two-finger gripper with a mimic joint.
- A simulated 2D LiDAR.
- An RGB-D camera with an optical frame.
- A Gazebo assessment environment containing objects and a loading bay.
- A SLAM Toolbox mapping configuration.
- A saved occupancy-grid map for localization and navigation.
- Nav2 navigation and waypoint execution.
- Colour-based object detection using RGB and depth images.
- An autonomous pick-and-place executable.

The repository includes configuration files, launch files, RViz
configurations, robot meshes, maps, test records and project documentation.

## Coursework information

| Field | Details |
|---|---|
| Module | PDE4430 — Mobile Robotics |
| Institution | Middlesex University Dubai |
| Student | Shafaq Mandha |
| Student ID | M00914211 |
| ROS distribution | ROS 2 Jazzy |
| Simulator | Gazebo Harmonic |
| Robot | Clawdrown |
| Primary language | Python, XML/Xacro, CMake and YAML |
| License | Apache-2.0 |

## System requirements

The project is developed for:

- Ubuntu with ROS 2 Jazzy installed.
- Gazebo Harmonic and the ROS-Gazebo integration packages.
- `colcon` build tools.
- `xacro`.
- `ros2_control` and `gz_ros2_control`.
- `slam_toolbox`.
- Nav2 and Nav2 Simple Commander.
- RViz2.
- OpenCV and `cv_bridge`.
- A working graphics environment for Gazebo and RViz.

The project has been developed and tested in a virtual-machine environment.
Simulation performance depends on the host computer, graphics acceleration
and virtual-machine configuration.

## Repository structure

```text
M00914211_ShafaqMandha_PDE4430_Coursework/
│
├── clawdrown_description/
│   ├── urdf/
│   ├── meshes/
│   ├── launch/
│   ├── rviz/
│   └── lidar_testing_logs/
│
├── clawdrown_gazebo/
│   └── launch/
│
├── clawdrown_control/
│   ├── config/
│   ├── launch/
│   └── controller_testing_logs/
│
├── clawdrown_teleop/
│   ├── clawdrown_teleop/
│   └── teleop_testing_logs/
│
├── clawdrown_slam/
│   ├── config/
│   ├── launch/
│   ├── maps/
│   ├── rviz/
│   ├── docs/
│   └── slam_testing_logs/
│
├── clawdrown_navigation/
│   ├── config/
│   ├── launch/
│   ├── scripts/
│   ├── rviz/
│   └── navigation_testing_logs/
│
├── clawdrown_perception/
│   ├── clawdrown_perception/
│   ├── launch/
│   └── perception_testing_logs/
│
├── clawdrown_bringup/
│   ├── launch/
│   └── rviz/
│
├── src/
│   └── ros2_assessment_world/
│       ├── launch/
│       ├── scripts/
│       ├── tools/
│       ├── worlds/
│       └── docs/
│
├── docs/
│   ├── node_graphs/
│   └── tf_frames/
│
├── README.md
└── .gitignore
```

### Package responsibilities

| Package | Responsibility |
|---|---|
| [`clawdrown_description`](clawdrown_description/) | Robot Xacro/URDF, meshes, sensor and joint definitions |
| [`clawdrown_gazebo`](clawdrown_gazebo/) | Gazebo Harmonic simulation launch and robot spawning |
| [`clawdrown_control`](clawdrown_control/) | ros2_control configuration and controller launch |
| [`clawdrown_teleop`](clawdrown_teleop/) | Keyboard-based robot teleoperation |
| [`clawdrown_slam`](clawdrown_slam/) | SLAM Toolbox configuration, mapping launch and saved maps |
| [`clawdrown_navigation`](clawdrown_navigation/) | Nav2 configuration, waypoint and pick-and-place executables |
| [`clawdrown_perception`](clawdrown_perception/) | RGB-D camera object detection |
| [`clawdrown_bringup`](clawdrown_bringup/) | Integrated launch modes and RViz configurations |
| [`assessment_bay`](src/ros2_assessment_world/) | Gazebo assessment world, object spawning and environment utilities |

## Robot hardware and sensors

### Mobile base

The robot uses four continuous wheel joints:

- `front_left_wheel_joint`
- `front_right_wheel_joint`
- `rear_left_wheel_joint`
- `rear_right_wheel_joint`

The simulated base is controlled through the ROS 2 differential-drive
controller. The controller configuration is stored in
[`controllers.yaml`](clawdrown_control/config/controllers.yaml).

### Gripper

The robot has two gripper links:

- `right_gripper_link`
- `left_gripper_link`

The left gripper joint mimics the right gripper joint with an inverse
multiplier. This provides coordinated opening and closing.

### LiDAR

The robot description includes `lidar_link` and `lidar_sensor_link`.
The Gazebo LiDAR sensor uses the sensor frame for its simulated scan data.

The LiDAR is used for obstacle sensing and the mapping/navigation pipeline.

### RGB-D camera

The camera is represented by:

- `clawdrown_camera_link`
- `camera_optical_frame`

The perception pipeline uses RGB images, depth images and camera
calibration information to estimate object positions.

## Installation

Clone the repository:

```bash
git clone https://github.com/ShafaqMandha/M00914211_ShafaqMandha_PDE4430_Coursework.git
cd M00914211_ShafaqMandha_PDE4430_Coursework
```

Source ROS 2 Jazzy:

```bash
source /opt/ros/jazzy/setup.bash
```

Install any missing dependencies using rosdep:

```bash
sudo apt update
sudo apt install python3-rosdep python3-colcon-common-extensions
sudo rosdep init 2>/dev/null || true
rosdep update

rosdep install --from-paths . --ignore-src -r -y
```

Build the workspace:

```bash
colcon build --symlink-install
```

Source the workspace:

```bash
source install/setup.bash
```

For a new terminal, source both ROS 2 and the workspace again:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/shafaqmandha/M00914211_ShafaqMandha_PDE4430_Coursework
source install/setup.bash
```

## Running the project

### 1. Gazebo simulation

Start the robot and simulation:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/shafaqmandha/M00914211_ShafaqMandha_PDE4430_Coursework
source install/setup.bash

export GZ_SIM_RESOURCE_PATH="$GZ_SIM_RESOURCE_PATH:$(ros2 pkg prefix clawdrown_description)/share"

ros2 launch clawdrown_gazebo clawdrown_gazebo.launch.py render_engine:=ogre2
```

The Gazebo launch is responsible for starting the simulation, spawning
Clawdrown and bringing up the configured simulation integration.

### 2. Robot description in RViz

The robot description and RViz configuration are available through:

```bash
ros2 launch clawdrown_description display.launch.py
```

### 3. Teleoperation

Run the teleoperation executable in a separate interactive terminal:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/shafaqmandha/M00914211_ShafaqMandha_PDE4430_Coursework
source install/setup.bash

ros2 run clawdrown_teleop teleop_node
```

The teleoperation node reads keyboard input and publishes velocity and
gripper commands. Keep it in a terminal that supports interactive keyboard
input.

### 4. SLAM mapping

The integrated bringup has a SLAM mode:

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=slam
```

The SLAM configuration is located at
[`slam_toolbox.yaml`](clawdrown_slam/config/slam_toolbox.yaml).

The mapping RViz configuration is
[`slam_view.rviz`](clawdrown_bringup/rviz/slam_view.rviz).

### 5. Navigation and localization

Start the integrated navigation mode:

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=navigation
```

Alternatively, start the navigation launch directly:

```bash
ros2 launch clawdrown_navigation navigation_bringup.launch.py
```

The saved map is located at:

- [`assessment_bay_final.yaml`](clawdrown_slam/maps/assessment_bay_final.yaml)
- [`assessment_bay_final.pgm`](clawdrown_slam/maps/assessment_bay_final.pgm)

The Nav2 configuration is
[`nav2_params.yaml`](clawdrown_navigation/config/nav2_params.yaml).

When using a workflow that requires manual localization, set the robot's
initial pose in RViz using **2D Pose Estimate** and allow AMCL to converge
before sending navigation goals.

### 6. Waypoint navigation

The waypoint commander is installed by the navigation package:

```bash
ros2 run clawdrown_navigation waypoint_commander.py
```

Use the waypoint sequence and coordinates defined in the executable and
its corresponding test records.

### 7. RGB-D object detection

Start the perception mode:

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=perception
```

The camera bridge and detector can also be started separately:

```bash
ros2 launch clawdrown_perception camera_bridge.launch.py
```

```bash
ros2 launch clawdrown_perception perception.launch.py
```

View the camera stream with:

```bash
ros2 run rqt_image_view rqt_image_view
```

The detector identifies the red ball, blue sphere and green cylinder using
colour segmentation and depth information.

### 8. Navigation and perception together

The integrated mission bringup mode starts the simulation, camera bridge,
detector and navigation/localization stack:

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=mission
```

This starts the integrated systems; it does not automatically execute the
pick-and-place script.

### 9. Autonomous pick and place

After the simulation, perception and Nav2 are running, and the robot has a
valid localization estimate, run:

```bash
ros2 run clawdrown_navigation autonomous_pick_place.py
```

The executable is located at
[`autonomous_pick_place.py`](clawdrown_navigation/scripts/autonomous_pick_place.py).

The current implementation uses object-specific approach and pick poses
and a shared drop location. Review the script and its runtime logs before
running the mission in a new environment. The object detection topics must
be available for objects whose configuration requires detection.

## ROS 2 architecture

The system is organized into simulation, control, perception, mapping and
navigation subsystems.

The node graph source is available here:

- [Clawdrown ROS 2 node graph](docs/node_graphs/clawdrown_nodes.mmd)
- [Node graph documentation](docs/node_graphs/README.md)

The graph describes the main communication paths between Gazebo, the ROS
bridge, robot state publisher, ros2_control, SLAM Toolbox, Nav2 and the
RGB-D detector. It is a logical system overview, not a claim that every
node is active in every launch mode.

## TF frame structure

The robot's fixed and articulated links are described in the Xacro model.

The TF diagram source is available here:

- [Clawdrown TF tree](docs/tf_frames/clawdrown_tf_tree.mmd)
- [TF frame documentation](docs/tf_frames/README.md)

The principal navigation transform chain is:

```text
map
 └── odom
      └── base_footprint
           └── base_link
```

The robot's wheel, gripper, LiDAR and camera frames are descendants of
`base_link`. The `map` and `odom` transforms are provided by the
localization/mapping system and odometry pipeline.

## Topics and interfaces

The following are the principal interfaces used by the project.

| Topic | Message type | Purpose |
|---|---|---|
| `/clawdrown/camera/image` | `sensor_msgs/msg/Image` | RGB camera image |
| `/clawdrown/camera/depth_image` | `sensor_msgs/msg/Image` | Depth image |
| `/clawdrown/camera/camera_info` | `sensor_msgs/msg/CameraInfo` | Camera calibration |
| `/clawdrown/ball_position` | `geometry_msgs/msg/PointStamped` | Red ball position |
| `/clawdrown/blue_sphere_position` | `geometry_msgs/msg/PointStamped` | Blue sphere position |
| `/clawdrown/green_cylinder_position` | `geometry_msgs/msg/PointStamped` | Green cylinder position |
| `/diff_drive_controller/cmd_vel` | `geometry_msgs/msg/TwistStamped` | Differential-drive velocity command |
| `/diff_drive_controller/odom` | `nav_msgs/msg/Odometry` | Wheel odometry |
| `/joint_states` | `sensor_msgs/msg/JointState` | Robot joint states |
| `/clawdrown/scan` | `sensor_msgs/msg/LaserScan` | Simulated LiDAR scan |
| `/map` | `nav_msgs/msg/OccupancyGrid` | Occupancy grid map |

The gripper controller uses a `std_msgs/msg/Float64MultiArray` command
interface configured in the ros2_control setup. Verify the active
controller topic names with `ros2 topic list` when running a particular
launch configuration.

Useful inspection commands:

```bash
ros2 node list
ros2 topic list
ros2 topic list -t
ros2 topic info /clawdrown/scan
ros2 topic echo /joint_states --once
ros2 topic echo /clawdrown/ball_position --once
ros2 control list_controllers
ros2 run tf2_tools view_frames
```

## Coursework worksheet mapping

| Coursework stage | Implementation | Main repository location |
|---|---|---|
| URDF / Xacro | Robot links, joints, meshes and sensors | [`clawdrown_description`](clawdrown_description/) |
| Gazebo | Robot simulation and world integration | [`clawdrown_gazebo`](clawdrown_gazebo/) |
| RViz | Robot, mapping and navigation visualization | [`RViz configurations`](clawdrown_bringup/rviz/) |
| ros2_control | Differential drive, joint states and gripper control | [`clawdrown_control`](clawdrown_control/) |
| Teleoperation | Keyboard control | [`clawdrown_teleop`](clawdrown_teleop/) |
| SLAM | LiDAR-based mapping | [`clawdrown_slam`](clawdrown_slam/) |
| Nav2 | Localization, planning and navigation | [`clawdrown_navigation`](clawdrown_navigation/) |
| Simple Commander | Waypoint and navigation task execution | [`waypoint_commander.py`](clawdrown_navigation/scripts/waypoint_commander.py) |
| Object detection | RGB-D colour-based object localization | [`clawdrown_perception`](clawdrown_perception/) |
| Pick and place | Autonomous navigation and gripper sequence | [`autonomous_pick_place.py`](clawdrown_navigation/scripts/autonomous_pick_place.py) |

## Verification and testing evidence

Testing records are maintained alongside the relevant packages.

| Area | Test records |
|---|---|
| ros2_control | [CT-01 to CT-11 and summary](clawdrown_control/controller_testing_logs/) |
| Teleoperation | [CT-12 to CT-20 and summary](clawdrown_teleop/teleop_testing_logs/) |
| LiDAR | [LIDAR-TEST-01 to 06](clawdrown_description/lidar_testing_logs/) |
| SLAM | [SLAM-TEST-01 to 06](clawdrown_slam/slam_testing_logs/) |
| SLAM summary | [LiDAR and SLAM testing summary](clawdrown_slam/docs/LIDAR_SLAM_TESTING_SUMMARY.md) |
| Navigation | [NT-01 to NT-10 and summary](clawdrown_navigation/navigation_testing_logs/) |
| Object detection | [BT-01 to BT-06](clawdrown_perception/perception_testing_logs/) |
| Camera bridge | [CAM-01 to CAM-05](clawdrown_perception/perception_testing_logs/) |
| Perception summary | [Perception testing summary](clawdrown_perception/perception_testing_logs/PERCEPTION_TESTING_SUMMARY.md) |

The test records provide the detailed procedures, observations and
outcomes for the individual development stages. Refer to the relevant
test record rather than assuming that a component's presence in the
repository proves that it has passed every runtime test.

## Troubleshooting

### Gazebo cannot locate robot meshes

Source the workspace and append the description package's share directory
to the Gazebo resource path:

```bash
export GZ_SIM_RESOURCE_PATH="$GZ_SIM_RESOURCE_PATH:$(ros2 pkg prefix clawdrown_description)/share"
```

### ROS 2 packages cannot be found

In each new terminal:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/shafaqmandha/M00914211_ShafaqMandha_PDE4430_Coursework
source install/setup.bash
```

### Teleoperation cannot read keyboard input

Run `teleop_node` in its own interactive terminal. A launch process without
a usable terminal input stream may not support keyboard teleoperation.

### Nav2 is active but the robot is not localized

Check the map, TF tree and AMCL pose. Set the initial pose in RViz using
**2D Pose Estimate**, then wait for the localization estimate to converge.

### Costmaps or navigation displays are missing

Check that Nav2 is active, the correct RViz configuration is loaded, the
map frame is available and the expected costmap topics are being published.

### Object positions are not appearing

Check that the camera bridge is running and that RGB, depth and camera
information topics are publishing. Then check the detector subscriptions
and the three object-position topics.

## Known operational notes

- Run interactive keyboard teleoperation in a dedicated terminal.
- Navigation requires a valid localization estimate.
- The integrated `mission` bringup starts the required systems but the
  autonomous pick-and-place executable is run separately.
- Object detection depends on the RGB-D camera topics and valid depth data.
- The pick-and-place script contains environment-specific object poses.
  Recheck these poses if the assessment world or object placement changes.
- Simulation performance is affected by virtual-machine resources and
  graphics configuration.
- Use the test logs to distinguish verified behavior from functionality
  that is configured but still requires runtime validation.

## Acknowledgements

Developed as part of the PDE4430 Mobile Robotics coursework at
Middlesex University Dubai.

The project uses the ROS 2 ecosystem, Gazebo Harmonic, ros2_control,
SLAM Toolbox, Nav2, RViz2 and OpenCV.

## License

This repository is distributed under the Apache License 2.0.
See the [LICENSE](LICENSE) file if present in the repository.


---

## Project Demonstration

A video demonstration of Clawdrown and its coursework functionality can be added below.

- **Full project demonstration:** Add video link.
- **Gazebo simulation:** Add video link.
- **SLAM and autonomous navigation:** Add video link.
- **RGB-D perception and pick-and-place:** Add video link.

## Project Author and Technical Information

| Field | Details |
|---|---|
| Project | Clawdrown |
| Author | Shafaq Mandha |
| MISIS | M00914211 |
| Email | SM3819@live.mdx.ac.uk |
| University | Middlesex University Dubai |
| Programme | MSc Robotics |
| Module | PDE4430 — Mobile Robotics |
| Lecturer | Dr. Sameer Kishore |
| ROS distribution | ROS 2 Jazzy Jalisco |
| Simulator | Gazebo Harmonic |
| Main languages | Python, XML/Xacro, CMake and YAML |
| License | Apache-2.0 |

## Detailed Package Documentation

### 1. clawdrown_description

**Purpose:** Defines the robot's physical structure, appearance, joints, sensors and coordinate frames.

**Important files:**

- `urdf/clawdrown.urdf.xacro` — Main robot description.
- `urdf/clawdrown.gazebo.xacro` — Gazebo-specific configuration.
- `urdf/inertial_macros.xacro` — Reusable inertial definitions.
- `meshes/` — Robot visual and collision meshes.
- `launch/display.launch.py` — Standalone robot visualization.
- `rviz/clawdrown.rviz` — RViz configuration.

The model includes four wheel joints, two articulated gripper joints, LiDAR frames and an RGB-D camera.

**Standalone usage:**

```bash
ros2 launch clawdrown_description display.launch.py
```

### 2. clawdrown_gazebo

**Purpose:** Integrates Clawdrown into Gazebo Harmonic for physics-based simulation.

**Important file:**

- `launch/clawdrown_gazebo.launch.py`

The launch file starts the Gazebo simulation and spawns the robot with its configured simulation integration.

**Standalone usage:**

```bash
export GZ_SIM_RESOURCE_PATH="$GZ_SIM_RESOURCE_PATH:$(ros2 pkg prefix clawdrown_description)/share"

ros2 launch clawdrown_gazebo clawdrown_gazebo.launch.py render_engine:=ogre2
```

### 3. clawdrown_control

**Purpose:** Configures the robot's ROS 2 control interfaces and controllers.

**Important files:**

- `config/controllers.yaml`
- `launch/controllers.launch.py`

**Controllers:**

| Controller | Type | Responsibility |
|---|---|---|
| `joint_state_broadcaster` | JointStateBroadcaster | Publishes joint states |
| `diff_drive_controller` | DiffDriveController | Differential-drive velocity control |
| `gripper_controller` | ForwardCommandController | Gripper position control |

**Main configuration values:**

| Parameter | Value |
|---|---:|
| Wheel radius | 0.065 m |
| Wheel separation | 0.369 m |
| Controller update rate | 100 Hz |

**Main interfaces:**

- `/diff_drive_controller/cmd_vel` — `geometry_msgs/msg/TwistStamped`
- `/diff_drive_controller/odom` — `nav_msgs/msg/Odometry`
- `/joint_states` — `sensor_msgs/msg/JointState`

The gripper uses a `std_msgs/msg/Float64MultiArray` command interface. Check the active controller configuration for its exact command topic.

Inspect controllers:

```bash
ros2 control list_controllers
ros2 control list_hardware_interfaces
```

### 4. clawdrown_teleop

**Purpose:** Provides keyboard-based manual robot control.

**Main executable:**

- `clawdrown_teleop/teleop_node.py`

Run:

```bash
ros2 run clawdrown_teleop teleop_node
```

The node provides manual movement and gripper control. It should be run in a dedicated interactive terminal that supports keyboard input.

### 5. clawdrown_slam

**Purpose:** Performs simultaneous localization and mapping using SLAM Toolbox and simulated LiDAR data.

**Important files:**

- `config/slam_toolbox.yaml`
- `launch/online_async_launch.py`
- `maps/assessment_bay_final.yaml`
- `maps/assessment_bay_final.pgm`
- `rviz/clawdrown_mapping.rviz`
- `docs/LIDAR_SLAM_TESTING_SUMMARY.md`

**Main interfaces:**

- `/clawdrown/scan` — LiDAR input.
- `/map` — Generated occupancy-grid map.
- `map`, `odom` and robot body TF frames.

Launch integrated SLAM:

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=slam
```

Save a map:

```bash
ros2 run nav2_map_server map_saver_cli -f ~/clawdrown_map
```

### 6. clawdrown_navigation

**Purpose:** Provides autonomous navigation, waypoint execution and pick-and-place functionality.

**Important files:**

- `config/nav2_params.yaml`
- `launch/navigation_bringup.launch.py`
- `scripts/cmd_vel_relay.py`
- `scripts/waypoint_commander.py`
- `scripts/autonomous_pick_place.py`
- `rviz/clawdrown_nav2.rviz`

The navigation package integrates Nav2 localization, planning, control, costmaps and navigation behaviours.

Launch navigation:

```bash
ros2 launch clawdrown_navigation navigation_bringup.launch.py
```

The integrated bringup alternative is:

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=navigation
```

When AMCL localization is used, set the robot's initial pose through RViz using **2D Pose Estimate** and allow localization to converge before sending goals.

### 7. clawdrown_perception

**Purpose:** Implements RGB-D camera-based object detection.

**Important files:**

- `clawdrown_perception/ball_detector.py`
- `launch/camera_bridge.launch.py`
- `launch/perception.launch.py`
- `perception_testing_logs/`

The detector uses colour segmentation and depth information to estimate the positions of three assessment objects.

| Object | Published topic |
|---|---|
| Red ball | `/clawdrown/ball_position` |
| Blue sphere | `/clawdrown/blue_sphere_position` |
| Green cylinder | `/clawdrown/green_cylinder_position` |

The detected positions use `geometry_msgs/msg/PointStamped`.

Launch the camera bridge:

```bash
ros2 launch clawdrown_perception camera_bridge.launch.py
```

Launch the detector in another terminal:

```bash
ros2 launch clawdrown_perception perception.launch.py
```

View the camera feed:

```bash
ros2 run rqt_image_view rqt_image_view
```

### 8. clawdrown_bringup

**Purpose:** Provides integrated launch configurations for Clawdrown.

**Important files:**

- `launch/bringup.launch.py`
- `launch/mission.launch.py`
- `rviz/urdf_view.rviz`
- `rviz/slam_view.rviz`
- `rviz/navigation_view.rviz`

**Supported bringup modes:**

| Mode | Purpose |
|---|---|
| `urdf` | Robot simulation and visualization |
| `teleop` | Manual teleoperation |
| `slam` | SLAM mapping |
| `navigation` | Nav2 navigation |
| `perception` | RGB-D object detection |
| `mission` | Integrated perception and navigation setup |

Examples:

```bash
# SLAM
ros2 launch clawdrown_bringup bringup.launch.py mode:=slam

# Navigation
ros2 launch clawdrown_bringup bringup.launch.py mode:=navigation

# Perception
ros2 launch clawdrown_bringup bringup.launch.py mode:=perception

# Mission systems
ros2 launch clawdrown_bringup bringup.launch.py mode:=mission
```

The mission bringup starts the required systems but does not automatically execute the pick-and-place script. Run that executable separately.

---

## Robot Coordinate Frames

The principal robot frame hierarchy is:

```text
map
└── odom
    └── base_footprint
        └── base_link
            ├── front_left_wheel
            ├── front_right_wheel
            ├── rear_left_wheel
            ├── rear_right_wheel
            ├── left_gripper_link
            ├── right_gripper_link
            ├── lidar_link
            ├── lidar_sensor_link
            └── clawdrown_camera_link
                └── camera_optical_frame
```

The robot's fixed and articulated body transforms are defined in the Xacro model. The mapping or localization system provides the map-to-odometry relationship, while the odometry pipeline provides the robot's odometric transform.

**Detailed documentation:**

- [Clawdrown TF tree diagram](docs/tf_frames/clawdrown_tf_tree.mmd)
- [TF frame documentation](docs/tf_frames/README.md)

Generate a runtime TF report:

```bash
ros2 run tf2_tools view_frames
```

## ROS 2 Node Graphs

The node architecture documents the main communication paths between:

- Gazebo simulation.
- ROS-Gazebo integration.
- Robot state publisher.
- Controller manager.
- Joint state broadcaster.
- Differential-drive controller.
- Gripper controller.
- SLAM Toolbox.
- Nav2 localization and navigation.
- RGB-D camera bridge.
- Object detection.
- Navigation and pick-and-place executables.

**Detailed documentation:**

- [Clawdrown ROS 2 node graph](docs/node_graphs/clawdrown_nodes.mmd)
- [Node graph documentation](docs/node_graphs/README.md)

The diagram represents the logical system architecture. The active nodes vary depending on the selected launch mode.

## Assessment World

The `assessment_bay` package provides the Gazebo environment used for PDE4430 coursework.

**Location:** `src/ros2_assessment_world/`

**Important files:**

- `worlds/assessment_bay.sdf` — Gazebo world.
- `launch/assessment_bay.launch.py` — Assessment environment launch.
- `launch/spawn_objects.launch.py` — Object spawning launch.
- `scripts/spawn_objects.py` — Object spawning implementation.
- `docs/` — Environment diagrams and documentation.

The environment contains the assessment arena, loading bay and objects used for the perception and manipulation tasks.

The Clawdrown perception and pick-and-place implementation targets:

- Red ball.
- Blue sphere.
- Green cylinder.

The autonomous pick-and-place implementation is configured to transport the objects to a shared drop location.

## Scripted Waypoint Navigation

The navigation package provides a waypoint commander:

```bash
ros2 run clawdrown_navigation waypoint_commander.py
```

Before executing waypoint navigation:

1. Start the simulation.
2. Start the Nav2 navigation stack.
3. Set the initial pose in RViz when required.
4. Allow localization to converge.
5. Execute the waypoint commander.

Waypoints use map-frame coordinates and yaw in radians.

| Yaw | Direction |
|---|---|
| 0.0 | +X |
| 1.57 | +Y |
| 3.14 | -X |
| -1.57 | -Y |

Modify the waypoint list in `scripts/waypoint_commander.py` to change the navigation sequence.

Rebuild the package when necessary:

```bash
colcon build --symlink-install --packages-select clawdrown_navigation
source install/setup.bash
```

## Autonomous Pick and Place

The autonomous pick-and-place executable is:

```bash
ros2 run clawdrown_navigation autonomous_pick_place.py
```

The implementation coordinates the following operations:

1. Navigate towards an object's configured approach pose.
2. Open the gripper.
3. Wait for object detection where required.
4. Navigate to the configured pick pose.
5. Close the gripper.
6. Navigate to the common drop location.
7. Open the gripper to release the object.

Object-specific poses and detection requirements are configured in:

`scripts/autonomous_pick_place.py`

**Operational consideration:** The pick-and-place poses are environment-specific. Verify the robot's localization and object positions before running the mission in a changed environment.

The mission bringup and the pick-and-place executable are separate operations.

## Prerequisites and Dependencies

The development environment uses:

- Ubuntu 24.04 LTS.
- ROS 2 Jazzy Jalisco.
- Gazebo Harmonic.
- Python 3.12 or compatible ROS Jazzy Python environment.
- colcon.
- rosdep.
- xacro.
- ros2_control and ros2_controllers.
- Gazebo ROS integration packages.
- SLAM Toolbox.
- Nav2 and Nav2 Simple Commander.
- RViz2.
- OpenCV and cv_bridge.

Install commonly required dependencies:

```bash
sudo apt update

sudo apt install -y \
  python3-colcon-common-extensions \
  python3-rosdep \
  python3-vcstool \
  ros-jazzy-ros-gz \
  ros-jazzy-gz-ros2-control \
  ros-jazzy-ros2-control \
  ros-jazzy-ros2-controllers \
  ros-jazzy-navigation2 \
  ros-jazzy-nav2-bringup \
  ros-jazzy-slam-toolbox \
  ros-jazzy-rviz2 \
  ros-jazzy-xacro \
  ros-jazzy-cv-bridge \
  ros-jazzy-vision-opencv \
  ros-jazzy-rqt-image-view
```

Install package dependencies:

```bash
sudo rosdep init 2>/dev/null || true
rosdep update
rosdep install --from-paths . --ignore-src -r -y
```

## Useful Development and Debugging Commands

**Nodes and topics:**

```bash
ros2 node list
ros2 topic list
ros2 topic list -t
ros2 topic hz /clawdrown/scan
```

**Controllers:**

```bash
ros2 control list_controllers
ros2 control list_hardware_interfaces
```

**TF:**

```bash
ros2 run tf2_tools view_frames
ros2 run tf2_ros tf2_echo map base_footprint
```

**Navigation:**

```bash
ros2 topic echo /amcl_pose --once
ros2 topic echo /diff_drive_controller/odom --once
ros2 topic echo /map --once
```

**Perception:**

```bash
ros2 topic echo /clawdrown/ball_position --once
ros2 topic echo /clawdrown/blue_sphere_position --once
ros2 topic echo /clawdrown/green_cylinder_position --once
```

## Known Issues and Operational Limitations

The following considerations apply to the current implementation:

1. **Virtual-machine performance:** Gazebo rendering and simulation speed depend on host resources and graphics configuration.
2. **Initial localization:** Nav2 requires an appropriate initial pose when using AMCL.
3. **LiDAR and SLAM:** Mapping quality depends on valid sensor data and a consistent TF and odometry pipeline.
4. **Camera perception:** Detection requires valid RGB, depth and camera information topics.
5. **Pick-and-place coordinates:** Object poses are configured for the assessment environment and may require adjustment if the world changes.
6. **Mission execution:** Integrated mission bringup starts the required systems but does not automatically execute the pick-and-place script.
7. **Runtime verification:** Successful compilation and package configuration do not independently establish that every subsystem works correctly in simulation. Refer to the testing logs for observed results.

## Development Workflow

The recommended development workflow is:

1. Modify the relevant ROS 2 package.
2. Build using `colcon build --symlink-install`.
3. Source the workspace.
4. Launch the relevant subsystem.
5. Verify nodes, topics, controllers and TF frames.
6. Record test results in the relevant testing log.
7. Update documentation and diagrams when the architecture changes.

Build an individual package:

```bash
colcon build --symlink-install --packages-select <package_name>
```

Build the entire workspace:

```bash
colcon build --symlink-install
```

## Contributing

Development improvements should follow the existing package structure.

- Declare dependencies in `package.xml`.
- Keep launch files in the relevant package's `launch/` directory.
- Store controller, navigation and SLAM configurations in their respective `config/` directories.
- Record verification procedures in the appropriate testing logs.
- Update the node graph and TF documentation when interfaces or frames change.
- Test changes before committing them.

## Acknowledgements

This project was developed as part of the PDE4430 Mobile Robotics coursework at Middlesex University Dubai.

The project builds upon the ROS 2 ecosystem and uses Gazebo Harmonic, ros2_control, SLAM Toolbox, Nav2, RViz2 and OpenCV.

Special acknowledgement to Dr. Sameer Kishore for coursework guidance.

## License

This project is intended to be distributed under the Apache License 2.0. Refer to the repository's `LICENSE` file for the applicable licence terms.
