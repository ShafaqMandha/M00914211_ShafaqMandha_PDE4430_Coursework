# NT-02: Initial Collision Incident

## Objective
Document initial waypoint navigation issues and identify potential collision risks.

## Test Description
An initial waypoint navigation sequence was executed using Nav2 Simple Commander.

## Observed Issues
1. During an earlier waypoint run, the robot collided with an obstacle.
2. The robot subsequently moved backwards.
3. During a later route attempt, the robot appeared to be heading towards a wall.
4. The test was manually interrupted using Ctrl+C to prevent further movement.

## Troubleshooting
- Reviewed the waypoint route.
- Reconsidered destinations near the outer map boundaries.
- Restored the robot's physical spawn position by restarting Gazebo.
- Reset the AMCL initial pose to the assessment starting position.

## Result
The initial route was not accepted as a successful collision-safe navigation test.

## Status
ISSUE IDENTIFIED - ROUTE REVISED

## Conclusion
The initial tests demonstrated the importance of selecting suitable waypoint positions and monitoring robot movement during autonomous navigation.
