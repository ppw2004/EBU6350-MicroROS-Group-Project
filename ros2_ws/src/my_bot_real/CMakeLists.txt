cmake_minimum_required(VERSION 3.8)
project(my_bot_real)

find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(nav_msgs REQUIRED)

install(DIRECTORY
  config
  launch
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS
  scripts/nav_waypoints_real.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
