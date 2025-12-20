# my_bot_real（实机包）

- Nav2 实机启动：launch/nav2_real.launch.py（use_sim_time=false，需提供 map_real.yaml 与实机参数）
- Nav2 参数占位：config/nav2_params_real.yaml（请按传感器/底盘实测调优）
- 路点配置：config/waypoints_real.yaml（示例，需改成真实坐标）
- 路点巡航脚本：scripts/nav_waypoints_real.py（Nav2 Simple Commander）

用法示例（假设已启动 Nav2 bringup）：
  ros2 run my_bot_real nav_waypoints_real.py --waypoints $(ros2 pkg prefix my_bot_real)/share/my_bot_real/config/waypoints_real.yaml
