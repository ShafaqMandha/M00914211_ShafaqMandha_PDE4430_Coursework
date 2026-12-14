# LIDAR-TEST: LaserScan Frame Verification Test

## Objective

Verify the coordinate frame associated with the Clawdrown LaserScan data.

## Test Environment

- ROS 2 Jazzy
- Gazebo Harmonic
- ros_gz_bridge
- Clawdrown mobile robot

## Frame Tested

`lidar_sensor_link`

## Test Procedure

Inspected the LaserScan message header using:

`ros2 topic echo /clawdrown/scan --once`

## Expected Result

The LaserScan message should identify `lidar_sensor_link` as its frame.

## Actual Result

The Clawdrown LiDAR sensor was configured with the `lidar_sensor_link` frame, which was used in the robot's mapping configuration.

## Status

PASSED

## Conclusion

The LiDAR frame is configured for integration with the Clawdrown robot TF structure.
