# my_bot_real (physical robot)

- Nav2 bringup: launch/nav2_real.launch.py (use_sim_time=false; provide map_real.yaml and tuned params)
- Nav2 parameters template: config/nav2_params_real.yaml (tune for your sensors/base)
- Waypoint configuration: config/waypoints_real.yaml (replace with real map coordinates)
- Waypoint runner: scripts/nav_waypoints_real.py (Nav2 Simple Commander)

Example (Nav2 already running):
  ros2 run my_bot_real nav_waypoints_real.py --waypoints $(ros2 pkg prefix my_bot_real)/share/my_bot_real/config/waypoints_real.yaml
