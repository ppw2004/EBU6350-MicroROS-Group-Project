#!/usr/bin/env python3
"""
实机 Nav2 路点巡航（Nav2 Simple Commander）。
- 读取 YAML 的 initial_pose + waypoints
- 设置初始位姿（可选）并等待 Nav2 活跃
- goThroughPoses 依次巡航

用法示例（假设已启动实机 Nav2 bringup，use_sim_time=false）：
  ros2 run my_bot_real nav_waypoints_real.py \
    --waypoints $(ros2 pkg prefix my_bot_real)/share/my_bot_real/config/waypoints_real.yaml
"""
import math
import argparse
from typing import List, Optional, Tuple

import rclpy
from rclpy.duration import Duration
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import yaml


def yaw_to_quat(yaw: float) -> Tuple[float, float]:
    half = yaw * 0.5
    return math.sin(half), math.cos(half)


def load_yaml(path: str) -> Tuple[Optional[dict], List[dict]]:
    with open(path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f) or {}
    return data.get('initial_pose'), data.get('waypoints', [])


def make_pose(node: Node, pose_dict: dict) -> PoseStamped:
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = node.get_clock().now().to_msg()
    pose.pose.position.x = float(pose_dict.get('x', 0.0))
    pose.pose.position.y = float(pose_dict.get('y', 0.0))
    pose.pose.position.z = 0.0
    z, w = yaw_to_quat(float(pose_dict.get('yaw', 0.0)))
    pose.pose.orientation.z = z
    pose.pose.orientation.w = w
    return pose


def main():
    parser = argparse.ArgumentParser(description='Nav2 waypoint runner (real robot).')
    parser.add_argument('--waypoints', required=True, help='YAML 路点文件（含 initial_pose/waypoints）')
    parser.add_argument('--wait-localization', type=float, default=3.0,
                        help='在发送目标前额外等待定位收敛的秒数，默认 3s，设 0 跳过')
    args = parser.parse_args()

    rclpy.init()
    navigator = BasicNavigator()

    init_dict, wp_dicts = load_yaml(args.waypoints)
    if init_dict:
        init_pose = make_pose(navigator, init_dict)
        navigator.setInitialPose(init_pose)

    # 等待 Nav2 活跃（默认等待 AMCL 与 BT navigator 就绪）
    navigator.waitUntilNav2Active(timeout=Duration(seconds=30.0))
    if args.wait_localization > 0:
        navigator.get_clock().sleep_for(Duration(seconds=args.wait_localization))

    waypoints = [make_pose(navigator, wp) for wp in wp_dicts]
    if not waypoints:
        print('未找到 waypoints，退出。')
        return

    navigator.goThroughPoses(waypoints)
    while not navigator.isTaskComplete():
        fb = navigator.getFeedback()
        if fb and fb.distance_remaining is not None:
            print(f'剩余距离: {fb.distance_remaining:.2f} m')
        navigator.get_clock().sleep_for(Duration(seconds=0.5))

    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        print('导航完成')
    elif result == TaskResult.CANCELED:
        print('导航被取消')
    elif result == TaskResult.FAILED:
        print('导航失败')
    else:
        print(f'导航结果未知: {result}')

    navigator.lifecycleShutdown()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
