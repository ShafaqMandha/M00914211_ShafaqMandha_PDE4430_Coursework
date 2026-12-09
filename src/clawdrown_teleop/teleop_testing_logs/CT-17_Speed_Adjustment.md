# CT-17: Speed Adjustment Test

## Objective

Verify that the teleoperation node allows the user to increase and decrease linear and angular movement speeds within configured limits.

## Test Environment

- ROS 2 Jazzy
- Gazebo simulation
- Clawdrown mobile robot
- diff_drive_controller
- Keyboard teleoperation node

## Speed Configuration

- Initial linear speed: 0.20 m/s
- Initial angular speed: 0.80 rad/s
- Maximum linear speed: 0.50 m/s
- Maximum angular speed: 1.50 rad/s

## Test Procedure

1. Pressed the `Q` key repeatedly to increase the speeds.
2. Observed the updated speed values in the terminal.
3. Verified that the values stopped increasing at the configured maximum limits.
4. Pressed the `Z` key to decrease the speeds.

## Expected Result

The `Q` key should increase both speed values, while the `Z` key should decrease them. The values should remain within the configured minimum and maximum limits.

## Actual Result

The terminal displayed increasing speed values when `Q` was pressed. The maximum values were limited to 0.50 m/s linear speed and 1.50 rad/s angular speed. The `Z` key decreased the speed values.

## Status

PASSED

## Conclusion

Speed adjustment operates correctly, and the configured speed limits prevent the robot from exceeding the maximum permitted values.
