# SLAM-TEST: Online Occupancy Mapping Test

## Objective

Verify that SLAM generates an occupancy map while Clawdrown moves through the simulation.

## Test Environment

- ROS 2 Jazzy
- Gazebo Harmonic
- RViz2
- SLAM Toolbox
- Clawdrown mobile robot

## Test Procedure

Started the SLAM mapping session and used keyboard teleoperation to move Clawdrown through the environment.

Observed the occupancy map during robot movement.

## Expected Result

The occupancy map should update as the robot explores the environment.

## Actual Result

Clawdrown was moved through the simulation during the mapping session, and a full mapping run was completed.

## Status

PASSED

## Conclusion

Online occupancy mapping was performed using SLAM Toolbox.
