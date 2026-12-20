# Clawdrown ROS 2 Node Graph

The [node graph](clawdrown_nodes.mmd) provides a high-level view of the
Clawdrown ROS 2 architecture.

## Subsystems

1. **Simulation:** Gazebo Harmonic hosts the assessment world, robot and
   simulated sensors.
2. **Bridge:** ROS-Gazebo integration exposes simulated sensor data and
   interfaces to ROS 2.
3. **Control:** `controller_manager` manages the joint-state broadcaster,
   differential-drive controller and gripper controller.
4. **Robot state:** `robot_state_publisher` publishes the robot's link
   transforms using the Xacro/URDF model and joint states.
5. **Perception:** The RGB-D detector consumes image, depth and camera
   calibration data and publishes object positions.
6. **Mapping:** SLAM Toolbox consumes LiDAR scans and produces an occupancy
   map and localization transform while mapping.
7. **Navigation:** Nav2, AMCL, the waypoint commander and pick-and-place
   executable provide navigation task execution.

The graph is a logical architecture overview. Exact node names, topic
remappings and active components depend on the selected launch mode and
the installed package configuration.
