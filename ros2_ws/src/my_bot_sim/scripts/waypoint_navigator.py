#! /usr/bin/env python3
import time
from geometry_msgs.msg import PoseStamped
from rclpy.duration import Duration
import rclpy
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

"""
Example usage (simulation):
1) Start Gazebo and Nav2:
    ros2 launch my_bot_sim launch_sim.launch.py
    ros2 launch my_bot_sim navigation.launch.py
2) Run the waypoint script:
    python3 src/my_bot_sim/scripts/waypoint_navigator.py
"""

def main():
    rclpy.init()

    navigator = BasicNavigator()

    initial_pose = PoseStamped()
    initial_pose.header.frame_id = 'map'
    initial_pose.header.stamp = navigator.get_clock().now().to_msg()
    initial_pose.pose.position.x = 2.42
    initial_pose.pose.position.y = -0.849
    initial_pose.pose.position.z = 0.0
    # Facing north; adjust if your map origin differs
    initial_pose.pose.orientation.z = 0.707
    initial_pose.pose.orientation.w = 0.707

    print("Setting initial pose...")
    navigator.setInitialPose(initial_pose)

    print("Waiting for Nav2...")
    navigator.waitUntilNav2Active()
    print("Nav2 ready")

    goals_list = [
        {'x': 1.224, 'y': -0.814, 'w': 1.0},
        {'x': 0.224, 'y': -0.814, 'w': 1.0},
        {'x': 0.322, 'y': 0.104, 'w': 1.0},
        {'x': 3.32, 'y': 0.0769, 'w': 1.0},
        {'x': 3.35, 'y': 1.34, 'w': 1.0},
        {'x': 1.51, 'y': 1.49, 'w': 1.0},
        {'x': -0.622, 'y': 2.71, 'w': 1.0},
        {'x': 0.179, 'y': 3.37, 'w': 1.0}
    ]

    for i, goal_data in enumerate(goals_list):
        print(f"--> Navigating to waypoint {i+1}: (x={goal_data['x']}, y={goal_data['y']})")
        
        goal_pose = PoseStamped()
        goal_pose.header.frame_id = 'map'
        goal_pose.header.stamp = navigator.get_clock().now().to_msg()
        
        goal_pose.pose.position.x = float(goal_data['x'])
        goal_pose.pose.position.y = float(goal_data['y'])
        goal_pose.pose.position.z = 0.0
        goal_pose.pose.orientation.z = 0.0
        goal_pose.pose.orientation.w = float(goal_data['w'])

        navigator.goToPose(goal_pose)

        while not navigator.isTaskComplete():
            feedback = navigator.getFeedback()
            # print(f'距离目标还有: {feedback.distance_remaining:.2f} 米')
            # time.sleep(0.1)

        # 检查结果
        result = navigator.getResult()
        if result == TaskResult.SUCCEEDED:
            print(f"Reached waypoint {i+1}")
        elif result == TaskResult.CANCELED:
            print(f"Canceled at waypoint {i+1}")
            break
        elif result == TaskResult.FAILED:
            print(f"Failed at waypoint {i+1}, attempting next")
            continue

    print("Navigation complete.")
    rclpy.shutdown()

if __name__ == '__main__':
    main()
