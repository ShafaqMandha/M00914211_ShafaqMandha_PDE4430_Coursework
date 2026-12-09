# CT-20: Teleoperation Shutdown Test

## Objective

Verify that the keyboard teleoperation node shuts down safely when interrupted.

## Test Environment

- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- Keyboard teleoperation node

## Test Procedure

Pressed `Ctrl+C` in the terminal running the teleoperation node.

## Expected Result

The teleoperation node should shut down gracefully and publish a zero-velocity command during shutdown.

## Actual Result

The teleoperation node shut down successfully when interrupted using `Ctrl+C`.

## Status

PASSED

## Conclusion

The teleoperation node supports a successful shutdown procedure.
