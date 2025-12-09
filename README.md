# EBU6350-MicroROS-Group-Project
## initialization
sh ~/start_agent_computer.sh
source ~/ebu6350_ws/install/setup.bash
### slam
ros2 run tf2_ros static_transform_publisher --x 0 --y 0 --z 0 --yaw 0 --pitch 0 --roll 0 --frame-id base_link --child-frame-id laser_frame
ros2 launch yahboomcar_bringup yahboomcar_bringup_launch.py
ros2 launch slam_toolbox online_async_launch.py