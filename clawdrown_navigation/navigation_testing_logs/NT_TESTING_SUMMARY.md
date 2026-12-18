# Clawdrown Navigation Testing Summary

## Project
Clawdrown Mobile Robot

## Section
Section 5 - Navigation (Nav2)

## Platform
- Ubuntu 24.04
- ROS 2 Jazzy
- Gazebo Harmonic
- Nav2
- RViz

## Objectives
- Use a saved map for autonomous navigation.
- Configure global and local costmaps.
- Integrate the planner, controller and Behaviour Tree Navigator.
- Validate navigation goal reaching through RViz.
- Verify obstacle representation and inflation.
- Demonstrate autonomous robot movement.

## Test Results

| Test ID | Description | Result |
|---|---|---|
| NT-01 | Nav2 Bringup and Node Activation | PASSED |
| NT-02 | Saved Map and AMCL Localization | PASSED |
| NT-03 | Costmap and Obstacle Inflation Verification | PASSED |
| NT-04 | Planner, Controller and BT Navigator Verification | PASSED |
| NT-05 | RViz Goal Submission and Autonomous Movement | PASSED |
| NT-06 | Navigation Goal Reaching and Integrated Verification | PASSED |

## Testing Approach

The navigation system was evaluated through ROS 2 terminal commands,
Nav2 lifecycle and action inspection, RViz visualization and observation
of the robot in the Gazebo simulation.

The testing covered the saved occupancy grid map, AMCL localization,
global and local costmaps, obstacle inflation, path planning, controller
operation, Behaviour Tree navigation and velocity command processing.

The velocity command interface was corrected to ensure compatibility
between Nav2 Twist commands and the TwistStamped input required by the
Clawdrown differential drive controller.

Autonomous movement was subsequently observed in Gazebo, and a
navigation goal was reported as reached.

## Overall Result

**6 of 6 navigation test cases passed.**

## Conclusion

The Clawdrown Nav2 navigation system was successfully integrated with
the saved assessment bay map and Gazebo simulation.

The robot accepted navigation goals through RViz, executed autonomous
movement and successfully reached a navigation goal.

Section 5 - Navigation (Nav2) was completed successfully.

## Next Section

Section 6 - Waypoint Navigation using Nav2 Simple Commander.
