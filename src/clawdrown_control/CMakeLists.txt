cmake_minimum_required(VERSION 3.8)
project(clawdrown_control)

find_package(ament_cmake REQUIRED)

install(
  FILES config/controllers.yaml
  DESTINATION share/${PROJECT_NAME}/config
)

install(
  FILES launch/controllers.launch.py
  DESTINATION share/${PROJECT_NAME}/launch
)

ament_package()
