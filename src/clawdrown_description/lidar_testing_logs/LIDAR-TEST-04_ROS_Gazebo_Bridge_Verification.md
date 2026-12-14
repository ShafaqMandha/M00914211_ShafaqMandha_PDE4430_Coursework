# LIDAR-TEST: ROS-Gazebo LiDAR Bridge Verification Test

## Objective

Verify that LiDAR data from Gazebo is available to ROS 2 for mapping.

## Test Environment

- ROS 2 Jazzy
- Gazebo Harmonic
- ros_gz_bridge
- Clawdrown mobile robot

## Topic Tested

`/clawdrown/scan`

## Test Procedure

Started the ROS-Gazebo sensor bridge and used the LiDAR scan topic during the Clawdrown mapping workflow.

## Expected Result

The Gazebo LaserScan data should be available in ROS 2 as `sensor_msgs/msg/LaserScan`.

## Actual Result

The ROS LiDAR data was available during the mapping workflow, allowing the robot to perform the full arena mapping run.

## Status

PASSED

## Conclusion

The Gazebo LiDAR data was successfully made available to the ROS 2 mapping workflow.
