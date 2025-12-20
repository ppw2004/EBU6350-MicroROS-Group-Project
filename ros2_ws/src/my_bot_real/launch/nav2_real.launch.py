import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    pkg_name = 'my_bot_real'
    pkg_share = get_package_share_directory(pkg_name)

    params_file = os.path.join(pkg_share, 'config', 'nav2_params_real.yaml')
    map_file = os.path.join(pkg_share, 'config', 'map_real.yaml')  # 请替换为真实地图文件

    nav2_dir = get_package_share_directory('nav2_bringup')
    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(nav2_dir, 'launch', 'bringup_launch.py')),
        launch_arguments={
            'map': map_file,
            'params_file': params_file,
            'use_sim_time': 'false',
            'autostart': 'true',
            'launch_rviz': 'false'
        }.items()
    )

    return LaunchDescription([
        nav2_launch
    ])
