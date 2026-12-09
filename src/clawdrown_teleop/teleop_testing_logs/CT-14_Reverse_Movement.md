# CT-14: Reverse Movement Test

## Objective

Verify that the keyboard teleoperation node can command Clawdrown to move backwards.

## Test Environment

- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- diff_drive_controller
- Keyboard teleoperation node

## Test Procedure

Pressed the `X` key to command reverse movement.

## Expected Result

Clawdrown should move backwards in the simulation.

## Actual Result

Clawdrown successfully moved backwards in response to the keyboard command.

## Status

PASSED

## Conclusion

Reverse movement through keyboard teleoperation operates correctly.
