# Clawdrown TF Frame Documentation

The [TF frame diagram](clawdrown_tf_tree.mmd) is based on the robot link
and joint names in:

[`clawdrown_description/urdf/clawdrown.urdf.xacro`](../../clawdrown_description/urdf/clawdrown.urdf.xacro)

## Principal frames

| Frame | Role |
|---|---|
| `map` | Global map frame used by localization and navigation |
| `odom` | Locally continuous odometry frame |
| `base_footprint` | Robot planar reference frame |
| `base_link` | Main robot body frame |
| `lidar_link` | LiDAR visual/model link |
| `lidar_sensor_link` | Gazebo LiDAR sensor frame |
| `clawdrown_camera_link` | RGB-D camera body frame |
| `camera_optical_frame` | Camera optical coordinate frame |
| `front_left_wheel` | Front-left wheel link |
| `front_right_wheel` | Front-right wheel link |
| `rear_left_wheel` | Rear-left wheel link |
| `rear_right_wheel` | Rear-right wheel link |
| `right_gripper_link` | Right gripper link |
| `left_gripper_link` | Left gripper link |

## Transform ownership

- `robot_state_publisher` publishes transforms from the robot description
  and joint states.
- The differential-drive odometry pipeline supplies the odometry transform.
- SLAM Toolbox or the localization stack supplies the global map-to-odometry
  transform, depending on the active mode.

Generate a runtime TF report with:

```bash
ros2 run tf2_tools view_frames
```

Inspect a specific transform with:

```bash
ros2 run tf2_ros tf2_echo base_link lidar_sensor_link
```

The diagram documents the intended robot frame relationships. Use the
runtime TF report to verify that every transform is being published in a
specific launch configuration.
