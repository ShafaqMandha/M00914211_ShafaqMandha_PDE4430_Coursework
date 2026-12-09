# CT-15: Robot Rotation Test

## Objective

Verify that Clawdrown can rotate left and right using keyboard teleoperation.

## Test Environment

- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- diff_drive_controller
- Keyboard teleoperation node

## Test Procedure

1. Pressed the `A` key to command left rotation.
2. Pressed the `D` key to command right rotation.

## Expected Result

Clawdrown should rotate in the corresponding directions.

## Actual Result

Clawdrown successfully rotated left and right in response to the keyboard commands.

## Status

PASSED

## Conclusion

Left and right rotational movement through keyboard teleoperation operates correctly.
