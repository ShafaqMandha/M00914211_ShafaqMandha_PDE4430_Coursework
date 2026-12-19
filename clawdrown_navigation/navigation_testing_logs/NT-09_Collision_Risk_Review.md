# NT-03: Collision Risk Review and Route Revision

## Objective
Reduce the risk of the robot approaching arena walls and obstacles during waypoint navigation.

## Identified Risks
1. Waypoints close to arena boundaries could result in unsafe navigation.
2. Long transitions between destinations could produce paths that appeared to approach obstacles.
3. Incorrect localisation could cause the planned route to differ from the robot's actual position.
4. Collision-monitor configuration required attention during navigation testing.

## Changes Implemented
1. Replaced the earlier ten-waypoint route with eight more central destinations.
2. Selected destinations to cover both the left and right portions of the assessment map.
3. Avoided the outermost candidate waypoint positions.
4. Restarted Gazebo to restore the robot's physical spawn position.
5. Reset the AMCL initial pose to (0.0, -2.6) in the map frame.
6. Relaunched Nav2 and RViz before repeating the test.

## Collision Monitor Configuration Note
During earlier Nav2 troubleshooting, the FootprintApproach polygon was disabled and the velocity relay was configured to receive /cmd_vel_smoothed directly.

This bypassed the collision monitor output in the velocity command path. Therefore, the final waypoint test must not be interpreted as proof that collision-monitor protection was active.

Collision-monitor protection should be independently tested before claiming verified obstacle-stop functionality.

## Risk Controls During Testing
- Monitored robot movement in Gazebo and RViz.
- Used a revised central waypoint route.
- Interrupted navigation manually if the robot appeared to approach a wall unsafely.
- Checked robot localisation before starting the waypoint sequence.

## Result
The revised route was used for the final eight-waypoint navigation test.

## Status
ROUTE REVISED - COLLISION PROTECTION REQUIRES SEPARATE VALIDATION
