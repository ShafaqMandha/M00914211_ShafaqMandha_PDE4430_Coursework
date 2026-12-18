cmake_minimum_required(VERSION 3.8)
project(clawdrown_gazebo)

find_package(ament_cmake REQUIRED)

# Install the package folders
install(
  DIRECTORY
    worlds
    config
    launch
    rviz
  DESTINATION share/${PROJECT_NAME}
)

ament_package()

