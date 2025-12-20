# EBU6350-MicroROS-Group-Project

# 顶层概览

- ros2_ws/src/my_bot_sim：仿真包（Gazebo + Nav2），详见 ros2_ws/src/my_bot_sim/README.md
- ros2_ws/src/my_bot_real：实机包（Nav2 + 路点巡航），详见 ros2_ws/src/my_bot_real/README.md

## initialization（原有实机启动摘录，保留备查）
sh ~/start_agent_computer.sh
source ~/ebu6350_ws/install/setup.bash
### slam
ros2 run tf2_ros static_transform_publisher --x 0 --y 0 --z 0 --yaw 0 --pitch 0 --roll 0 --frame-id base_link --child-frame-id laser_frame
ros2 launch yahboomcar_bringup yahboomcar_bringup_launch.py
ros2 launch slam_toolbox online_async_launch.py

构建：在 ros2_ws 下运行 colcon build（build/install/log 可清理后重建）。
