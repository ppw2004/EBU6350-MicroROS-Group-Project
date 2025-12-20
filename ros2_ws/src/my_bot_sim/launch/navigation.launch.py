import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    pkg_name = 'my_bot_sim'
    pkg_share = get_package_share_directory(pkg_name)

    params_file_path = os.path.join(pkg_share, 'config', 'nav2_params.yaml')

    map_file_path = os.path.join(pkg_share, 'maps', 'perfect_map.yaml')

    nav2_dir = get_package_share_directory('nav2_bringup')
    nav2_launch_dir = os.path.join(nav2_dir, 'launch')

    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(nav2_launch_dir, 'bringup_launch.py')),
        launch_arguments={
            'map': map_file_path,
            'params_file': params_file_path,
            'use_sim_time': 'true',
            'autostart': 'true',
            'launch_rviz': 'true'
        }.items()
    )

    return LaunchDescription([
        nav2_launch
    ])