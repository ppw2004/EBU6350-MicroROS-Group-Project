import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class SensorReader(Node):
    def __init__(self):
        super().__init__('sensor_reader')
        # 创建订阅者：
        # 1. 消息类型：LaserScan (雷达数据)
        # 2. 话题名称：'/scan' (这是标准雷达话题名)
        # 3. 回调函数：self.listener_callback (每次收到数据都会自动调用这个函数)
        # 4. 队列长度：10 (防止数据积压)
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.listener_callback,
            10)
        self.subscription  # 防止变量被垃圾回收
        self.get_logger().info('传感器读取节点已启动，正在等待雷达数据...')

    def listener_callback(self, msg):
        # msg.ranges 是一个包含 360 度距离数据的数组（单位：米）
        # 通常雷达是 360 度扫描，数组长度可能是 360, 720 等
        
        # 我们取正前方的数据来看看 (通常是数组的中间，或者第0个，取决于安装方向)
        # 这里为了演示，我们打印前、左、右三个方向的大致距离
        
        # 注意：有些雷达如果在该方向没有障碍物，会返回 'inf' (无穷大)
        
        mid_index = len(msg.ranges) // 2
        front_dist = msg.ranges[0]             # 假设 0 是正前方 (视雷达安装而定)
        left_dist = msg.ranges[mid_index // 2] # 左侧
        back_dist = msg.ranges[mid_index]      # 正后方
        
        self.get_logger().info(
            f'雷达数据 -> 正前: {front_dist:.2f}m | 左侧: {left_dist:.2f}m | 后方: {back_dist:.2f}m'
        )

def main(args=None):
    rclpy.init(args=args)
    sensor_reader = SensorReader()
    
    # 保持节点运行，直到按 Ctrl+C 退出
    rclpy.spin(sensor_reader)

    # 销毁节点并关闭 ROS 通信
    sensor_reader.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()