#! /usr/bin/env python3
import time
from geometry_msgs.msg import PoseStamped
from rclpy.duration import Duration
import rclpy
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

"""
使用说明：
1. 确保仿真环境和导航已经启动：
   ros2 launch my_bot_sim launch_sim.launch.py
   ros2 launch my_bot_sim navigation.launch.py
2. 直接运行此脚本，它会自动设置初始位置并开始巡航：
   python3 src/my_bot_sim/scripts/waypoint_navigator.py
"""

def main():
    rclpy.init()

    navigator = BasicNavigator()

    # ==========================================
    # 1. 设置初始位置 (Start Pose)
    # 起点: (2.42, -0.849, 0.00247)
    # ==========================================
    initial_pose = PoseStamped()
    initial_pose.header.frame_id = 'map'
    initial_pose.header.stamp = navigator.get_clock().now().to_msg()
    initial_pose.pose.position.x = 2.42
    initial_pose.pose.position.y = -0.849
    initial_pose.pose.position.z = 0.0
    
    # --- 设置朝向 (四元数 Quaternion) ---
    # 朝东 ( 0度): z = 0.0,    w = 1.0
    # 朝北 (90度): z = 0.707,  w = 0.707
    # 朝西 (180度): z = 1.0,    w = 0.0
    # 朝南 (-90度): z = -0.707, w = 0.707
    
    # 这里选择【朝北】作为示例 (请根据地图实际情况选择)
    initial_pose.pose.orientation.z = 0.707
    initial_pose.pose.orientation.w = 0.707

    print("正在设置初始位置...")
    navigator.setInitialPose(initial_pose)

    # 等待 Nav2 启动完成
    print("等待 Nav2 启动...")
    navigator.waitUntilNav2Active()
    print("Nav2 已就绪！")

    # ==========================================
    # 2. 定义路径点列表
    # ==========================================
    goals_list = [
        # 途径点 1 (0.224,-0.814)
        {'x': 1.224, 'y': -0.814, 'w': 1.0},

        {'x': 0.224, 'y': -0.814, 'w': 1.0},
        
        # 途径点 2 (0.322,0.104)
        {'x': 0.322, 'y': 0.104, 'w': 1.0},
        
        # 途径点 3 (3.32,0.0769)
        {'x': 3.32, 'y': 0.0769, 'w': 1.0},
        
        # 途径点 4 (3.35,1.34)
        {'x': 3.35, 'y': 1.34, 'w': 1.0},
        
        # 途径点 5 (1.51,1.49)
        {'x': 1.51, 'y': 1.49, 'w': 1.0},
        
        # 途径点 6 (-0.622,2.71)
        {'x': -0.622, 'y': 2.71, 'w': 1.0},
        
        # 终点 (0.179,3.37)
        {'x': 0.179, 'y': 3.37, 'w': 1.0}
    ]

    for i, goal_data in enumerate(goals_list):
        print(f"--- 正在前往第 {i+1} 个目标点: (x={goal_data['x']}, y={goal_data['y']}) ---")
        
        goal_pose = PoseStamped()
        goal_pose.header.frame_id = 'map'
        goal_pose.header.stamp = navigator.get_clock().now().to_msg()
        
        goal_pose.pose.position.x = float(goal_data['x'])
        goal_pose.pose.position.y = float(goal_data['y'])
        goal_pose.pose.position.z = 0.0
        goal_pose.pose.orientation.z = 0.0
        goal_pose.pose.orientation.w = float(goal_data['w'])

        # 发送目标点
        navigator.goToPose(goal_pose)

        # 监控任务直到完成
        while not navigator.isTaskComplete():
            feedback = navigator.getFeedback()
            # print(f'距离目标还有: {feedback.distance_remaining:.2f} 米')
            # time.sleep(0.1)

        # 检查结果
        result = navigator.getResult()
        if result == TaskResult.SUCCEEDED:
            print(f"到达第 {i+1} 个点！")
        elif result == TaskResult.CANCELED:
            print(f"任务被取消：第 {i+1} 个点")
            break
        elif result == TaskResult.FAILED:
            print(f"任务失败：第 {i+1} 个点")
            print("尝试前往下一个点...")
            continue

    print("所有导航任务结束。")
    rclpy.shutdown()

if __name__ == '__main__':
    main()
