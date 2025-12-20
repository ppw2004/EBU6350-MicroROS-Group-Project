import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch_ros.actions import Node
import xacro

def generate_launch_description():

    # 1. 指定包名
    pkg_name = 'my_bot_sim'

    # 2. 获取 World 文件路径
    pkg_share = get_package_share_directory(pkg_name)
    world_file_path = os.path.join(pkg_share, 'worlds', 'my_maze.world')

    # 3. 获取 URDF 文件
    xacro_file = os.path.join(pkg_share, 'urdf', 'robot.urdf.xacro')
    doc = xacro.process_file(xacro_file)
    robot_description_config = doc.toxml()
    
    # 4. 创建 robot_state_publisher 节点
    # 【修复点】：增加了 'use_sim_time': True
    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description_config,
            'use_sim_time': True  # <--- 这行代码至关重要！
        }]
    )

    # 5. 启动 Gazebo
    gazebo_server = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')]),
        launch_arguments={
            'verbose': 'true', 
            'world': world_file_path
        }.items()
    )

    # 6. 生成机器人实体
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description',
                   '-entity', 'my_bot'],
        output='screen'
    )

    # 7. 返回启动描述
    return LaunchDescription([
        node_robot_state_publisher,
        gazebo_server,
        spawn_entity,
    ])