# CT-05: Robot Rotation Test

## Objective
Verify that Clawdrown can rotate using differential drive control.

## Test Environment
- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- diff_drive_controller

## Test Procedure
An angular velocity command was sent through `/diff_drive_controller/cmd_vel`.

## Expected Result
The robot should physically rotate in Gazebo in response to the angular velocity command.

## Actual Result
Physical robot rotation was confirmed during testing.

## Status
PASSED

## Evidence
The result was confirmed by the user. Fresh terminal and Gazebo evidence should be captured where practical.

## Conclusion
The differential drive system successfully rotated the robot.
