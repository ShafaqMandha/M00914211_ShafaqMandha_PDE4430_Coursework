# CT-06: Gripper Movement Test

## Objective
Verify that the gripper controller operates the right gripper joint.

## Test Environment
- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- gripper_controller

## Test Procedure
A position command was published to `/gripper_controller/commands`.

Previously used command:
`ros2 topic pub --once /gripper_controller/commands std_msgs/msg/Float64MultiArray "{data: [-0.3]}"`

## Expected Result
The right gripper finger should move in response to the position command.

## Actual Result
The gripper movement was observed in Gazebo.

## Status
PASSED

## Evidence
The movement was visually confirmed during the earlier testing session.

## Conclusion
The gripper controller successfully controlled the right gripper joint.
