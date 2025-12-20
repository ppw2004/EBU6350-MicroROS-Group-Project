# my_bot_sim (simulation)

- Gazebo assets and robot model: urdf/, worlds/
- Nav2 simulation launch: launch/launch_sim.launch.py, launch/navigation.launch.py (use_sim_time=true)
- Nav2 parameters for sim: config/nav2_params.yaml
- Waypoint demo script: scripts/waypoint_navigator.py
- Example maps: maps/

Build/run: from ros2_ws, run `colcon build`, source install, then launch as needed.