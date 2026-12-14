# LIDAR-TEST: Gazebo Robot and Sensor Verification Test

## Objective

Verify that the Clawdrown robot and its LiDAR sensor are present in the assessment simulation.

## Test Environment

- ROS 2 Jazzy
- Gazebo Harmonic
- Assessment Bay simulation

## Test Procedure

Executed:

`gz model --list`

and:

`gz topic -l | grep scan`

## Expected Result

Clawdrown should appear in the Gazebo model list, and its LiDAR topics should be available.

## Actual Result

The Gazebo model list included `clawdrown`. The LiDAR topics `/clawdrown/scan` and `/clawdrown/scan/points` were also listed.

## Status

PASSED

## Conclusion

The Clawdrown robot and its LiDAR sensor are present in the Gazebo simulation.
