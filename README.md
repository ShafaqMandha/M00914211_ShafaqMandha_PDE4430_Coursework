# Clawdrown — PDE4430 Mobile Robotics Coursework

**Author:** Shafaq Mandha  
**Student ID:** M00914211  
**Email:** SM3819@live.mdx.ac.uk  
**University:** Middlesex University Dubai  
**Programme:** MSc Robotics  
**Module:** PDE4430 — Mobile Robotics  
**Lecturer:** Dr. Sameer Kishore  

---

## 1. Project Overview

Clawdrown is a ROS 2 mobile robotics project developed as part of the PDE4430 Mobile Robotics coursework. It implements a simulated four-wheel mobile robot equipped with a parallel gripper, LiDAR sensor, and RGB-D camera.

The project integrates robot modelling, physics-based simulation, motion control, mapping, autonomous navigation, computer vision, and manipulation within a modular ROS 2 workspace.

The development follows the robotics pipeline:

```text
URDF / Xacro
     ↓
Gazebo Simulation
     ↓
RViz Visualisation
     ↓
ros2_control
     ↓
Keyboard Teleoperation
     ↓
SLAM and Mapping
     ↓
Nav2 Autonomous Navigation
     ↓
Waypoint Navigation
     ↓
RGB-D Object Detection
     ↓
Autonomous Pick and Place
```

### Key Features

- Four-wheel mobile robot with differential-drive control.
- Parallel gripper with synchronised joints.
- Simulated LiDAR for environmental sensing.
- RGB-D camera for image and depth information.
- Gazebo Harmonic simulation.
- RViz2 robot and sensor visualisation.
- Keyboard teleoperation.
- SLAM Toolbox mapping.
- Nav2 localisation and autonomous navigation.
- Waypoint navigation using Nav2 Simple Commander.
- Camera-based object detection.
- Autonomous pick-and-place mission script.
- Modular launch configurations and subsystem testing evidence.

### Technology Stack

| Component | Technology |
|---|---|
| Operating System | Ubuntu 24.04 LTS |
| Robotics Middleware | ROS 2 Jazzy Jalisco |
| Simulation | Gazebo Harmonic |
| Robot Modelling | URDF / Xacro |
| Programming | Python, XML, CMake, YAML |
| Visualisation | RViz2 |
| Robot Control | ros2_control |
| Mapping | SLAM Toolbox |
| Navigation | Nav2 |
| Perception | OpenCV, cv_bridge |

---

## 2. Project Media

> **All media in this section is currently a placeholder. Images and the demonstration video will be added later.**

### 2.1 Video Demonstration

<!-- Replace VIDEO_URL_TO_BE_ADDED with the final demonstration URL. -->

[Watch the Clawdrown Demonstration](VIDEO_URL_TO_BE_ADDED)

<!-- Optional video thumbnail: docs/images/clawdrown_video_thumbnail.png -->

### 2.2 Robot Model and Simulation

<!-- Add images when available:
![Clawdrown Robot Model](docs/images/clawdrown_robot_model.png)
![Clawdrown Gazebo Simulation](docs/images/clawdrown_gazebo_overview.png)
-->

### 2.3 Mapping and Navigation

<!-- Add images when available:
![SLAM Map](docs/images/clawdrown_slam_map.png)
![Nav2 Costmaps](docs/images/clawdrown_nav2_costmaps.png)
-->

### 2.4 Perception and Manipulation

<!-- Add images when available:
![Camera Object Detection](docs/images/clawdrown_camera_detection.png)
![Autonomous Pick and Place](docs/images/clawdrown_pick_place.png)
-->

### 2.5 ROS 2 Architecture

<!-- Add images when available:
![ROS 2 Node Graph](docs/images/clawdrown_node_graph.png)
![TF2 Frame Tree](docs/images/clawdrown_tf_tree.png)
-->

### 2.6 Assessment Environment

<!-- Add image when available:
![Assessment Environment](docs/images/assessment_bay_world.png)
-->

---

## 3. Robot Design and Configuration

### 3.1 Mobile Base

Clawdrown uses a four-wheel configuration with the following wheel joints:

- `front_left_wheel_joint`
- `front_right_wheel_joint`
- `rear_left_wheel_joint`
- `rear_right_wheel_joint`

The robot uses the ROS 2 differential-drive controller configured in `controllers.yaml`.

| Parameter | Value |
|---|---:|
| Wheel radius | 0.065 m |
| Wheel separation | 0.369 m |
| Controller update rate | 100 Hz |
| Drive controller | `diff_drive_controller` |

### 3.2 Parallel Gripper

The gripper consists of:

- `right_gripper_link`
- `left_gripper_link`

The left gripper joint mimics the right gripper joint using an inverse multiplier, allowing both sides to move in opposite directions.

### 3.3 Sensor Configuration

**LiDAR**

The simulated LiDAR supplies laser scan data for mapping and navigation.

| Property | Configuration |
|---|---|
| Scan topic | `/clawdrown/scan` |
| Message type | `sensor_msgs/msg/LaserScan` |
| Sensor frames | `lidar_link`, `lidar_sensor_link` |

**RGB-D Camera**

The RGB-D camera provides image, depth, and calibration information.

| Property | Configuration |
|---|---|
| Camera frame | `clawdrown_camera_link` |
| Optical frame | `camera_optical_frame` |
| RGB image | `/clawdrown/camera/image` |
| Depth image | `/clawdrown/camera/depth_image` |
| Camera information | `/clawdrown/camera/camera_info` |

---

## 4. Workspace Architecture

The repository is organised into modular ROS 2 packages. Each package is responsible for a distinct part of the robot system.

### 4.1 Repository Structure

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
│   ├── images/
│   ├── node_graphs/
│   └── tf_frames/
│
├── README.md
└── .gitignore
```

### 4.2 Package Responsibilities

| Package | Description |
|---|---|
| `clawdrown_description` | URDF/Xacro robot model, meshes, links, joints, and sensor definitions. |
| `clawdrown_gazebo` | Gazebo Harmonic simulation and robot spawning. |
| `clawdrown_control` | ros2_control configuration and controller launch files. |
| `clawdrown_teleop` | Keyboard-based robot teleoperation. |
| `clawdrown_slam` | SLAM Toolbox configuration, mapping launch files, and saved maps. |
| `clawdrown_navigation` | Nav2 configuration, waypoint navigation, and autonomous pick-and-place scripts. |
| `clawdrown_perception` | RGB-D camera processing and object detection. |
| `clawdrown_bringup` | Integrated launch configurations for robot operating modes. |
| `ros2_assessment_world` | Assessment world, object spawning scripts, and supporting utilities. |

### 4.3 Integrated Bringup Modes

The `clawdrown_bringup` package provides the following modes:

| Mode | Purpose |
|---|---|
| `urdf` | Robot description and visualisation workflow. |
| `teleop` | Simulation and manual control workflow. |
| `slam` | Mapping workflow. |
| `navigation` | Localisation and autonomous navigation workflow. |
| `perception` | Camera and object detection workflow. |
| `mission` | Integrated mission systems workflow. |

---

## 5. Installation and Dependencies

### 5.1 Prerequisites

- Ubuntu 24.04 LTS.
- ROS 2 Jazzy Jalisco.
- Gazebo Harmonic.
- Python 3.12.
- Colcon and rosdep.
- Xacro and RViz2.
- ros2_control and ROS 2 controllers.
- Gazebo ROS integration.
- SLAM Toolbox.
- Nav2 and Nav2 Simple Commander.
- OpenCV, cv_bridge, and rqt_image_view.

Simulation performance in a virtual machine depends on host CPU, memory, graphics support, and virtualisation settings.

### 5.2 Install Required Packages

```bash
sudo apt update

sudo apt install -y \
  python3-colcon-common-extensions \
  python3-rosdep \
  python3-vcstool \
  ros-jazzy-ros-gz \
  ros-jazzy-gz-ros2-control \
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

### 5.3 Clone the Repository

```bash
git clone https://github.com/ShafaqMandha/M00914211_ShafaqMandha_PDE4430_Coursework.git

cd M00914211_ShafaqMandha_PDE4430_Coursework
```

### 5.4 Initialise rosdep

If rosdep has not previously been initialised:

```bash
sudo rosdep init
rosdep update
```

If already initialised:

```bash
rosdep update
```

### 5.5 Install Workspace Dependencies and Build

```bash
source /opt/ros/jazzy/setup.bash

rosdep install --from-paths . --ignore-src -r -y

colcon build --symlink-install

source install/setup.bash
```

For every new terminal, source the ROS distribution and workspace:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/shafaqmandha/M00914211_ShafaqMandha_PDE4430_Coursework
source install/setup.bash
```

---

## 6. Running Clawdrown

### 6.1 Start Gazebo

```bash
source /opt/ros/jazzy/setup.bash

cd ~/shafaqmandha/M00914211_ShafaqMandha_PDE4430_Coursework
source install/setup.bash

export GZ_SIM_RESOURCE_PATH="$GZ_SIM_RESOURCE_PATH:$(ros2 pkg prefix clawdrown_description)/share"

ros2 launch clawdrown_gazebo clawdrown_gazebo.launch.py render_engine:=ogre2
```

### 6.2 Display the Robot in RViz

```bash
ros2 launch clawdrown_description display.launch.py
```

### 6.3 Start Keyboard Teleoperation

Run in a dedicated terminal:

```bash
ros2 run clawdrown_teleop teleop_node
```

### 6.4 Start SLAM

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=slam
```

### 6.5 Start Autonomous Navigation

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=navigation
```

Alternatively:

```bash
ros2 launch clawdrown_navigation navigation_bringup.launch.py
```

### 6.6 Start Perception

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=perception
```

### 6.7 Start Integrated Mission Systems

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=mission
```

Mission mode starts the supporting simulation, camera bridge, detection, and navigation/localisation systems. The autonomous pick-and-place executable must be started separately.

---

## 7. Mapping, Localisation and Navigation

### 7.1 SLAM

The SLAM subsystem uses SLAM Toolbox to process LiDAR scan data and generate an occupancy grid map.

Main configuration:

```text
clawdrown_slam/config/slam_toolbox.yaml
```

Saved map:

```text
clawdrown_slam/maps/assessment_bay_final.yaml
clawdrown_slam/maps/assessment_bay_final.pgm
```

Mapping requires valid scan data, odometry, and TF transforms.

### 7.2 Nav2

The navigation subsystem uses Nav2 for localisation, path planning, and robot navigation.

Main configuration:

```text
clawdrown_navigation/config/nav2_params.yaml
```

When using AMCL, set the robot's initial pose in RViz using **2D Pose Estimate** and allow localisation to converge before sending navigation goals.

### 7.3 Waypoint Navigation

The waypoint navigation implementation uses Nav2 Simple Commander.

Script:

```text
clawdrown_navigation/scripts/waypoint_commander.py
```

Run:

```bash
ros2 run clawdrown_navigation waypoint_commander.py
```

The navigation stack must be active, with a valid map, localisation, and required TF transforms.

---

## 8. Camera-Based Object Detection

The perception subsystem processes RGB-D camera data to identify objects and publish their positions.

### 8.1 Camera Bridge

```bash
ros2 launch clawdrown_perception camera_bridge.launch.py
```

### 8.2 Object Detection

```bash
ros2 launch clawdrown_perception perception.launch.py
```

Alternatively, launch the integrated perception mode:

```bash
ros2 launch clawdrown_bringup bringup.launch.py mode:=perception
```

### 8.3 View Camera Images

```bash
ros2 run rqt_image_view rqt_image_view
```

### 8.4 Object Position Topics

| Object | Topic | Message Type |
|---|---|---|
| Red ball | `/clawdrown/ball_position` | `geometry_msgs/msg/PointStamped` |
| Blue ball / sphere | `/clawdrown/blue_sphere_position` | `geometry_msgs/msg/PointStamped` |
| Green cylinder | `/clawdrown/green_cylinder_position` | `geometry_msgs/msg/PointStamped` |

Inspect a detection:

```bash
ros2 topic echo /clawdrown/ball_position --once
```

---

## 9. Autonomous Pick and Place

The autonomous manipulation workflow is implemented in:

```text
clawdrown_navigation/scripts/autonomous_pick_place.py
```

Run:

```bash
ros2 run clawdrown_navigation autonomous_pick_place.py
```

The mission is designed to process three objects:

- Red ball.
- Green cylinder.
- Blue ball / sphere.

All three objects share a common drop location.

### Mission Sequence

```text
Initialise Mission
       ↓
Receive Object Position
       ↓
Navigate Towards Object
       ↓
Approach Object
       ↓
Operate Gripper
       ↓
Pick Object
       ↓
Navigate to Common Drop Location
       ↓
Release Object
       ↓
Continue with Next Object
```

The integrated mission bringup and the pick-and-place executable are separate operations. The supporting systems must be ready before starting the autonomous script.

---

## 10. TF2 Frames and ROS 2 Interfaces

### 10.1 TF2 Frame Hierarchy

The main robot frame structure is:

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

The mapping or localisation system provides the map-to-odometry relationship. The odometry pipeline provides the odom-to-robot relationship, while the robot description defines the body, wheel, gripper, and sensor transforms.

Generate a TF frame diagram:

```bash
ros2 run tf2_tools view_frames
```

Inspect a transform:

```bash
ros2 run tf2_ros tf2_echo map base_footprint
```

### 10.2 Main ROS 2 Interfaces

| Topic | Message Type | Function |
|---|---|---|
| `/diff_drive_controller/cmd_vel` | `geometry_msgs/msg/TwistStamped` | Drive velocity commands. |
| `/diff_drive_controller/odom` | `nav_msgs/msg/Odometry` | Wheel odometry. |
| `/joint_states` | `sensor_msgs/msg/JointState` | Joint state information. |
| `/clawdrown/scan` | `sensor_msgs/msg/LaserScan` | LiDAR data. |
| `/map` | `nav_msgs/msg/OccupancyGrid` | Occupancy grid map. |
| `/clawdrown/camera/image` | Image | RGB camera data. |
| `/clawdrown/camera/depth_image` | Image | Depth camera data. |
| `/clawdrown/camera/camera_info` | CameraInfo | Camera calibration. |
| `/clawdrown/ball_position` | `geometry_msgs/msg/PointStamped` | Red ball position. |
| `/clawdrown/blue_sphere_position` | `geometry_msgs/msg/PointStamped` | Blue sphere position. |
| `/clawdrown/green_cylinder_position` | `geometry_msgs/msg/PointStamped` | Green cylinder position. |

The gripper command interface uses `std_msgs/msg/Float64MultiArray`; consult the active controller configuration for its command topic.

### 10.3 Inspection Commands

```bash
# List ROS 2 nodes
ros2 node list

# List topics
ros2 topic list -t

# Inspect controllers
ros2 control list_controllers

# Inspect LiDAR
ros2 topic info /clawdrown/scan

# Check LiDAR publishing rate
ros2 topic hz /clawdrown/scan

# Inspect odometry
ros2 topic echo /diff_drive_controller/odom --once

# Inspect the map
ros2 topic echo /map --once

# Inspect AMCL localisation
ros2 topic echo /amcl_pose --once

# Inspect joint states
ros2 topic echo /joint_states --once
```

---

## 11. Assessment Environment

The `ros2_assessment_world` package provides the simulated assessment environment, world files, object spawning scripts, and supporting utilities.

The environment is used to test robot movement, sensing, mapping, navigation, object detection, and manipulation.

The saved assessment map is maintained in:

```text
clawdrown_slam/maps/
├── assessment_bay_final.yaml
└── assessment_bay_final.pgm
```

---

## 12. Testing and Verification

Testing procedures and recorded observations are organised within the relevant package directories.

| Subsystem | Test Identifiers |
|---|---|
| ros2_control | CT-01 to CT-11 |
| Teleoperation | CT-12 to CT-20 |
| LiDAR | LIDAR-TEST-01 to LIDAR-TEST-06 |
| SLAM | SLAM-TEST-01 to SLAM-TEST-06 |
| Navigation | NT-01 to NT-10 |
| Object Detection | BT-01 to BT-06 |
| Camera Bridge | CAM-01 to CAM-05 |

### Coursework Worksheet Mapping

| Coursework Area | Implementation |
|---|---|
| URDF / Xacro | `clawdrown_description` |
| Gazebo Simulation | `clawdrown_gazebo` |
| RViz Visualisation | RViz configurations |
| ros2_control | `clawdrown_control` |
| Teleoperation | `clawdrown_teleop` |
| SLAM | `clawdrown_slam` |
| Nav2 | `clawdrown_navigation` |
| Simple Commander | `waypoint_commander.py` |
| Object Detection | `clawdrown_perception` |
| Pick and Place | `autonomous_pick_place.py` |

The testing logs provide procedures and recorded observations. The presence of a package or a successful workspace build does not, by itself, establish that every subsystem has passed runtime testing.

---

## 13. Known Limitations and Troubleshooting

### Gazebo Cannot Find Robot Meshes

Export the robot description package resource path before launching Gazebo:

```bash
export GZ_SIM_RESOURCE_PATH="$GZ_SIM_RESOURCE_PATH:$(ros2 pkg prefix clawdrown_description)/share"
```

### ROS 2 Cannot Find a Package

Source the ROS distribution and workspace:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/shafaqmandha/M00914211_ShafaqMandha_PDE4430_Coursework
source install/setup.bash
```

If the package remains unavailable, rebuild the workspace.

### Teleoperation Does Not Respond

- Run teleoperation in a dedicated interactive terminal.
- Confirm the control system and differential-drive controller are active.
- Use the correct executable:

```bash
ros2 run clawdrown_teleop teleop_node
```

### Nav2 Does Not Localise

- Confirm that the map is loaded.
- Check the TF tree and odometry.
- Set the initial pose using RViz's **2D Pose Estimate** tool when using AMCL.
- Allow localisation to converge before sending goals.

### Nav2 Costmaps Are Missing

- Confirm that the navigation lifecycle nodes are active.
- Inspect the global and local costmap topics.
- Check the map and robot frames.
- Verify the RViz fixed frame and display configuration.

### Object Detection Topics Are Not Publishing

- Confirm that the camera bridge is running.
- Inspect RGB, depth, and camera information topics.
- Confirm that the perception node is active and subscribed to the expected inputs.
- Check the object-position topics.

### LiDAR or SLAM Problems

- Check whether `/clawdrown/scan` is publishing.
- Inspect the scan message and frame ID.
- Confirm that the LiDAR frame exists in TF.
- Confirm that odometry transforms are available.
- Verify the SLAM Toolbox scan topic configuration.

### Virtual Machine Performance

Gazebo performance and sensor update rates may vary with CPU allocation, memory, and graphics support. Resource availability can affect real-time simulation performance.

---

## 14. Development and Contribution

The workspace is designed to support modular development. When extending the project:

1. Keep package responsibilities separated.
2. Update package dependencies when introducing new ROS 2 interfaces.
3. Build after modifying packages.
4. Test nodes and launch files independently before integration.
5. Maintain testing logs and supporting documentation.
6. Update this README when interfaces or functionality change.

Rebuild the workspace:

```bash
cd ~/shafaqmandha/M00914211_ShafaqMandha_PDE4430_Coursework

source /opt/ros/jazzy/setup.bash

colcon build --symlink-install

source install/setup.bash
```

---

## 15. Acknowledgements

This project was developed as part of the PDE4430 Mobile Robotics coursework at Middlesex University Dubai.

Acknowledgements are extended to the module lecturer, university laboratory resources, and the ROS 2 and Gazebo open-source communities for the tools and documentation supporting this project.

---

## 16. License

The project is identified as using the Apache License 2.0. Refer to the repository's `LICENSE` file for the applicable license text.

---

**Clawdrown — PDE4430 Mobile Robotics Coursework**  
**Middlesex University Dubai | MSc Robotics | 2026**
