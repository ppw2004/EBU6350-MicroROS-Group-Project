import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # 1. 定义包名
    pkg_name = 'my_bot_sim'
    pkg_share = get_package_share_directory(pkg_name)

    # 2. 设定配置文件路径
    # (确保 nav2_params.yaml 已经在你的 config 文件夹里)
    params_file_path = os.path.join(pkg_share, 'config', 'nav2_params.yaml')

    # 3. 设定地图路径
    # (这里填你刚才保存的地图名, 必须是 .yaml 后缀)
    map_file_path = os.path.join(pkg_share, 'maps', 'perfect_map.yaml')

    # 4. 获取 nav2_bringup 包的 launch 目录
    nav2_dir = get_package_share_directory('nav2_bringup')
    nav2_launch_dir = os.path.join(nav2_dir, 'launch')

    # 5. 引用 nav2_bringup 的标准启动文件
    # 这是一个"万能"启动文件，它会自动启动 map_server, amcl, bt_navigator 等所有节点
    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(nav2_launch_dir, 'bringup_launch.py')),
        launch_arguments={
            'map': map_file_path,        # 加载你的地图
            'params_file': params_file_path, # 加载你的参数
            'use_sim_time': 'true',      # 【重要】仿真必须开这个！
            'autostart': 'true',         # 自动进入活动状态，不需要手动点 Startup
            'launch_rviz': 'true'        # 是否自动打开 RViz (设为 true 方便看)
        }.items()
    )

    return LaunchDescription([
        nav2_launch
    ])