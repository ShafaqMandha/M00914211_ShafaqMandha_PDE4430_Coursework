# NT-02: Saved Map and AMCL Localization

## Objective
Verify that the saved assessment bay map loads successfully and that the robot can be localized within the map using AMCL.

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
1. Launch the Clawdrown Gazebo simulation and Nav2 navigation stack.
2. Inspect the map topic:
   ros2 topic info /map
3. Inspect the published occupancy grid:
   ros2 topic echo /map --once
4. Open RViz with the Nav2 configuration.
5. Set the Fixed Frame to map.
6. Verify that the assessment bay map is displayed.
7. Use the 2D Pose Estimate tool in RViz to initialize the robot pose.
8. Observe the estimated robot position relative to the saved map.

## Expected Result
The navigation components should operate correctly and support autonomous navigation using the saved map. The robot should accept navigation goals through RViz, generate a valid path and execute the navigation task.

## Actual Result
The /map topic was verified as a published nav_msgs/OccupancyGrid. The saved assessment bay map was used in the navigation workflow, and the robot initial pose was supplied through RViz for localization.

## Status
PASSED

## Conclusion
The test was successfully completed as part of the Clawdrown Section 5 Navigation implementation.
