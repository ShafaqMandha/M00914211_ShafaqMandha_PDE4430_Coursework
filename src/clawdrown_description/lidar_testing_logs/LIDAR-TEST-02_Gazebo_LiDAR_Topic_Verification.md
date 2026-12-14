# LIDAR-TEST: Gazebo LiDAR Topic Verification Test

## Objective

Verify that Gazebo publishes the Clawdrown LiDAR topics.

## Test Environment

- ROS 2 Jazzy
- Gazebo Harmonic
- Clawdrown mobile robot

## Topics Tested

1. /clawdrown/scan
2. /clawdrown/scan/points

## Test Procedure

Executed:

`gz topic -l | grep scan`

## Expected Result

The Gazebo LiDAR scan and point-cloud topics should appear in the topic list.

## Actual Result

Both `/clawdrown/scan` and `/clawdrown/scan/points` appeared in the Gazebo topic list.

## Status

PASSED

## Conclusion

The Gazebo LiDAR topics are available in the simulation.
