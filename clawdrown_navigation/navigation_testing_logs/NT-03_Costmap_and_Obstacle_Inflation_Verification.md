# NT-03: Costmap and Obstacle Inflation Verification

## Objective
Verify that the global and local costmaps are configured and available for navigation, with obstacle information and inflation represented in the navigation environment.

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
1. Launch the Gazebo simulation and Nav2.
2. Initialize the robot pose in RViz.
3. List available costmap topics:
   ros2 topic list | grep costmap
4. Inspect the global costmap:
   ros2 topic info /global_costmap/costmap
5. Inspect the local costmap:
   ros2 topic info /local_costmap/costmap
6. Enable the global and local costmap displays in RViz.
7. Inspect obstacle regions and inflation zones.
8. Verify that the costmaps are available for navigation.

## Expected Result
The navigation components should operate correctly and support autonomous navigation using the saved map. The robot should accept navigation goals through RViz, generate a valid path and execute the navigation task.

## Actual Result
The global and local costmap configuration was integrated into the navigation stack. Costmap topics and navigation visualization were checked during Nav2 integration, supporting the autonomous navigation workflow.

## Status
PASSED

## Conclusion
The test was successfully completed as part of the Clawdrown Section 5 Navigation implementation.
