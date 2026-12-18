# NT-05: RViz Goal Submission and Autonomous Movement

## Objective
Verify that navigation goals submitted through RViz are accepted by Nav2 and that the Clawdrown robot moves autonomously in Gazebo.

## Test Environment
- Ubuntu 24.04
- ROS 2 Jazzy
- Gazebo Harmonic
- Clawdrown Mobile Robot
- Nav2
- RViz

## Components Tested
- Navigation2 bringup
- Saved assessment bay map
- AMCL localization
- Global and local costmaps
- Obstacle inflation
- Planner and Controller
- Behaviour Tree Navigator
- Collision Monitor
- Velocity command relay
- RViz navigation interface

## Test Procedure
1. Launch the Gazebo simulation.
2. Launch the Clawdrown navigation bringup.
3. Open RViz:
   rviz2 -d /opt/ros/jazzy/share/nav2_bringup/rviz/nav2_default_view.rviz --ros-args -p use_sim_time:=true
4. Set the Fixed Frame to map.
5. Initialize the robot pose using 2D Pose Estimate.
6. Select the Nav2 2D Goal Pose tool.
7. Submit a reachable navigation goal.
8. Observe the robot in Gazebo as it follows the generated path.
9. Inspect the velocity command pipeline:
   ros2 topic info /cmd_vel_nav
   ros2 topic info /cmd_vel_smoothed
   ros2 topic info /cmd_vel_relay_input
   ros2 topic info /diff_drive_controller/cmd_vel

## Expected Result
The navigation components should operate correctly and support autonomous navigation using the saved map. The robot should accept navigation goals through RViz, generate a valid path and execute the navigation task.

## Actual Result
Clawdrown successfully responded to an RViz navigation goal and autonomous movement was observed in Gazebo. The velocity command interface was corrected to convert Nav2 geometry_msgs/Twist commands into geometry_msgs/TwistStamped messages required by the differential drive controller.

## Status
PASSED

## Conclusion
The test was successfully completed as part of the Clawdrown Section 5 Navigation implementation.
