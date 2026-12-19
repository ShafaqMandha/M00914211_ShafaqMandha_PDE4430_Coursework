# NT-04: Final Eight-Waypoint Navigation Test

## Objective
Verify sequential autonomous navigation across central destinations on both sides of the assessment map.

## Test Environment
- ROS 2 Jazzy
- Gazebo Harmonic
- Nav2
- Nav2 Simple Commander
- Clawdrown mobile robot

## Test Procedure
1. Restart Gazebo and respawn Clawdrown at the assessment starting position.
2. Launch Nav2 navigation.
3. Publish the initial AMCL pose.
4. Launch RViz and verify localisation.
5. Execute waypoint_commander.py.
6. Monitor robot movement throughout the sequence.
7. Check the navigation result for every destination.

## Waypoint Sequence
1. (-0.21, -1.36)
2. (-0.11, -0.56)
3. (0.79, 0.44)
4. (0.49, 1.54)
5. (2.99, 0.63)
6. (2.79, -0.17)
7. (1.99, -0.06)
8. (2.59, -0.96)

## Actual Results
- Nav2 successfully became active.
- Waypoint 1: SUCCESS
- Waypoint 2: SUCCESS
- Waypoint 3: SUCCESS
- Waypoint 4: SUCCESS
- Waypoint 5: SUCCESS
- Waypoint 6: SUCCESS
- Waypoint 7: SUCCESS
- Waypoint 8: SUCCESS

## Final Navigation Result
8/8 waypoints successfully reached according to Nav2 TaskResult.

## Status
PASS - WAYPOINT NAVIGATION

## Limitations
Successful Nav2 goal results confirm completion of the navigation tasks but do not independently prove that no physical contact occurred.

Collision-monitor protection and obstacle-stop behaviour require separate testing.

## Conclusion
Clawdrown successfully completed the revised eight-waypoint navigation sequence using Nav2 BasicNavigator. The route covered central areas on both sides of the assessment map.
