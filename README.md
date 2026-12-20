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
