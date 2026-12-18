# CT-08: Joint State Verification

## Objective
Verify that the robot publishes the expected wheel and gripper joint states.

## Test Environment
- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot

## Test Procedure
Executed:
`ros2 topic echo /joint_states --once`

## Expected Result
The joint-state message should contain the four wheel joints and the two gripper joints, with position and velocity data.

## Actual Result
The following joints were observed:
- front_left_wheel_joint
- front_right_wheel_joint
- rear_left_wheel_joint
- rear_right_wheel_joint
- left_gripper_joint
- right_gripper_joint

Joint-state updates were observed during testing.

## Status
PASSED

## Evidence
The expected joint names and dynamic gripper response were recorded during the earlier test session.

## Conclusion
The joint-state publisher reported the expected robot joints.
