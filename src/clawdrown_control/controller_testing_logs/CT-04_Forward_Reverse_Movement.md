# CT-04: Forward and Reverse Movement Test

## Objective
Verify that Clawdrown can physically move forwards and backwards in Gazebo.

## Test Environment
- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- diff_drive_controller

## Test Procedure
Linear velocity commands were sent through `/diff_drive_controller/cmd_vel` to test forward and reverse movement.

Example command interface:
`geometry_msgs/msg/TwistStamped`

## Expected Result
A positive linear velocity should move the robot forwards. A negative linear velocity should move the robot backwards.

## Actual Result
Physical forward and reverse movement were confirmed in Gazebo.

## Status
PASSED

## Evidence
The result was confirmed by the user following physical movement testing. Capture fresh terminal and Gazebo evidence if available.

## Conclusion
Clawdrown successfully completed the forward and reverse movement tests.
