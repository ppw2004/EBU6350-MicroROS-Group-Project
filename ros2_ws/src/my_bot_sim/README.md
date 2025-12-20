# my_bot_sim（仿真包）

- Gazebo 场景与机器人模型：urdf/、worlds/
- Nav2 仿真启动：launch/launch_sim.launch.py、launch/navigation.launch.py（use_sim_time=true）
- Nav2 仿真参数：config/nav2_params.yaml
- 巡航脚本（仿真）：scripts/waypoint_navigator.py
- 地图示例：maps/

构建运行：在 ros2_ws 下 colcon build 后，source install，再 ros2 launch / ros2 run。