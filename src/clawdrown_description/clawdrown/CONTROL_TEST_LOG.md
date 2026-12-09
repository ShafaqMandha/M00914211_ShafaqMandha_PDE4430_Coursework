# Clawdrown Control System Testing

**Coursework:** PDE4430  
**Robot:** Clawdrown  
**ROS 2:** Jazzy  
**Simulator:** Gazebo

---

## CT-01: Controller Activation Verification

**Status:** PASSED

### Controllers verified

| Controller | Status |
|---|---|
| joint_state_broadcaster | ACTIVE |
| diff_drive_controller | ACTIVE |
| gripper_controller | ACTIVE |

### Test result

All three controllers successfully loaded and activated under the ROS 2 controller manager.

### Verification command

```bash
ros2 control list_controllers
```

**Outcome:** Controller activation successfully verified.
