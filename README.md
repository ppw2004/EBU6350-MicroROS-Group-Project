# EBU6350-MicroROS-Group-Project

## initialization
sh ~/start_agent_computer.sh
source ~/ebu6350_ws/install/setup.bash
### slam
ros2 run tf2_ros static_transform_publisher --x 0 --y 0 --z 0 --yaw 0 --pitch 0 --roll 0 --frame-id base_link --child-frame-id laser_frame
ros2 launch yahboomcar_bringup yahboomcar_bringup_launch.py
ros2 launch slam_toolbox online_async_launch.py

标准 ROS 2 工作区（已展开至 ros2_ws/），包含一个包 my_bot_sim：

- ros2_ws/src/my_bot_sim
	- launch：仿真启动（Gazebo）、导航启动（Nav2 bringup）。
	- config：Nav2 调参文件（仿真用）。
	- maps：示例地图（perfect_map.yaml 等）。
	- urdf：机器人模型及 Gazebo 插件（差速驱动 + 雷达）。
	- scripts：waypoint_navigator.py（Nav2 Simple Commander 巡航脚本）。
	- worlds：my_maze.world（Gazebo 场景）。

构建：在 ros2_ws 下运行 colcon build（build/install/log 已在仓库内，可清理后重建）。
