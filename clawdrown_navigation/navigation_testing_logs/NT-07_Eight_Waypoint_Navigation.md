# NT-01: Eight-Waypoint Navigation

## Objective
Verify autonomous navigation through eight sequential map-frame waypoints using Nav2 Simple Commander.

## Procedure
1. Launch Gazebo and spawn Clawdrown at the assessment starting position.
2. Launch Nav2 navigation.
3. Initialise the robot's AMCL pose.
4. Launch RViz and verify localisation.
5. Execute waypoint_commander.py.
6. Monitor the robot as it navigates through all eight destinations.
7. Verify the navigation result for each waypoint.

## Waypoints
1. (-0.21, -1.36)
2. (-0.11, -0.56)
3. (0.79, 0.44)
4. (0.49, 1.54)
5. (2.99, 0.63)
6. (2.79, -0.17)
7. (1.99, -0.06)
8. (2.59, -0.96)

## Actual Result
All eight waypoints reported SUCCESSFULLY REACHED.
Nav2 became active and completed the entire sequence.

## Status
PASS

## Summary
Eight out of eight navigation goals succeeded using Nav2 BasicNavigator.
