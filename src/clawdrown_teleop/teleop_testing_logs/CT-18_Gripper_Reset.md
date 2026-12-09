# CT-18: Gripper Reset Test

## Objective

Verify that the keyboard teleoperation node can return the gripper to its neutral position.

## Test Environment

- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- gripper_controller
- Keyboard teleoperation node

## Test Procedure

Pressed the `1` key to command the gripper to its neutral position.

## Expected Result

The gripper should move to the configured neutral position of 0.0.

## Actual Result

The gripper successfully returned to its neutral position after the keyboard command was issued.

## Status

PASSED

## Conclusion

The gripper reset command operates correctly.
