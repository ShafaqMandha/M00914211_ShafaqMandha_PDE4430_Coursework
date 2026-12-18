# NT-01: Nav2 Bringup and Node Activation

## Objective
Verify that the Nav2 navigation stack starts successfully and that the required navigation nodes become available.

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
1. Open a terminal in the Clawdrown workspace.
2. Source ROS 2 Jazzy and the workspace:
   source /opt/ros/jazzy/setup.bash
   source install/setup.bash
3. Launch the navigation stack:
   ros2 launch clawdrown_navigation navigation_bringup.launch.py
4. Inspect the available ROS 2 nodes:
   ros2 node list
5. Inspect lifecycle nodes and their states:
   ros2 lifecycle nodes
6. Verify that the required Nav2 components are available.

## Expected Result
The navigation components should operate correctly and support autonomous navigation using the saved map. The robot should accept navigation goals through RViz, generate a valid path and execute the navigation task.

## Actual Result
The Clawdrown navigation bringup was launched successfully. The required navigation components became available and the navigation stack was used for subsequent map, localization, planning and autonomous navigation operations.

## Status
PASSED

## Conclusion
The test was successfully completed as part of the Clawdrown Section 5 Navigation implementation.
