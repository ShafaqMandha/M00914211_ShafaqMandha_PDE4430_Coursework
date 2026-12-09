# CT-19: Gripper Open and Close Test

## Objective

Verify that the keyboard teleoperation node can open and close the Clawdrown gripper.

## Test Environment

- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- gripper_controller
- Keyboard teleoperation node

## Test Procedure

1. Pressed the `2` key to command the gripper to close.
2. Pressed the `3` key to command the gripper to open.
3. Observed the physical gripper movement in Gazebo.

## Expected Result

The gripper should close when the close command is issued and open when the open command is issued.

## Actual Result

The gripper successfully opened and closed. The original position values produced the opposite behaviour to the initial command labels. The keyboard instructions and terminal messages were corrected to match the verified physical behaviour, without changing the working position values.

## Status

PASSED

## Conclusion

Gripper opening and closing operate correctly. The keyboard instructions and terminal messages now accurately represent the physical gripper movements.
