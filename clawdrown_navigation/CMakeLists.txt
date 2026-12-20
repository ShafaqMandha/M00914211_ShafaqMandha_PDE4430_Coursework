cmake_minimum_required(VERSION 3.8)
project(clawdrown_navigation)

find_package(ament_cmake REQUIRED)

# Install navigation configuration and launch files.
install(
  DIRECTORY config launch
  DESTINATION share/${PROJECT_NAME}
)

# Install navigation Python executables.
install(
  PROGRAMS
    scripts/cmd_vel_relay.py
    scripts/waypoint_commander.py
  DESTINATION lib/${PROJECT_NAME}
)


install(
  PROGRAMS
    scripts/autonomous_pick_place.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
