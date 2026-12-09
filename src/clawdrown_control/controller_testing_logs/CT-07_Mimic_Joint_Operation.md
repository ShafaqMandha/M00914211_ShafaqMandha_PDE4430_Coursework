# CT-07: Mimic Joint Operation Test

## Objective
Verify that the left gripper joint follows the right gripper joint using the configured mimic relationship.

## Test Environment
- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot

## Test Procedure
A gripper position command was issued and the movement of both gripper fingers was observed.

## Expected Result
The left gripper finger should follow the right gripper finger in the opposite direction according to the configured mimic multiplier of -1.

## Actual Result
Both fingers moved, with the left finger following the right finger in the opposite direction.

## Status
PASSED

## Evidence
The opposite-direction movement was visually confirmed during testing.

## Conclusion
The gripper mimic joint relationship operated as expected.
