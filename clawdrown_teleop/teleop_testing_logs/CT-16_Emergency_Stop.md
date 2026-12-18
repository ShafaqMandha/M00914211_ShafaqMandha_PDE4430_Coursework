# CT-16: Emergency Stop Test

## Objective

Verify that the teleoperation node can immediately command Clawdrown to stop moving.

## Test Environment

- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- diff_drive_controller
- Keyboard teleoperation node

## Test Procedure

1. Commanded Clawdrown to move forward using the `W` key.
2. Pressed the `S` key to issue the stop command.
3. Observed the robot's movement and the velocity command output.

## Expected Result

The teleoperation node should publish a zero-velocity command, causing the robot to stop.

## Actual Result

The robot stopped after the `S` key was pressed. A visible difference in movement was observed during the test.

## Status

PASSED

## Conclusion

The keyboard emergency-stop command successfully stops Clawdrown by issuing a zero-velocity command.
