# CT-01: Controller Activation Test

## Objective
Verify that all required ROS 2 controllers are successfully loaded and active.

## Test Environment
- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot

## Controllers Tested
1. joint_state_broadcaster
2. diff_drive_controller
3. gripper_controller

## Test Procedure
Executed:
`ros2 control list_controllers`

## Expected Result
All three controllers should report the state `active`.

## Actual Result
All three controllers reported `active`, as confirmed by the test output.

## Status
PASSED

## Conclusion
The required controller instances are active and available for subsequent controller testing.
