#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class UltrasonicThreshold(Node):

    def __init__(self):
        super().__init__('ultrasonic_threshold')

        # Threshold distance (50 cm)
        self.threshold = 0.5

        # Subscribe to ultrasonic scan
        self.subscription = self.create_subscription(
            LaserScan,
            '/ultrasonic_scan',
            self.scan_callback,
            10
        )

        # Publisher for robot velocity
        self.cmd_pub = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.get_logger().info("Ultrasonic Threshold Node Started")

    def scan_callback(self, msg):

        # Filter out invalid readings
        valid_ranges = [
            r for r in msg.ranges
            if msg.range_min < r < msg.range_max
        ]

        if not valid_ranges:
            return

        # Closest detected object
        distance = min(valid_ranges)

        self.get_logger().info(
            f"Distance = {distance:.2f} m"
        )

        cmd = Twist()

        if distance < self.threshold:

            self.get_logger().info(
                "Obstacle detected -> Turning Right"
            )

            # Turn right
            cmd.linear.x = 0.5
            cmd.angular.z = -0.6

        else:

            self.get_logger().info(
                "Path Clear -> Moving Forward"
            )

            # Move forward
            cmd.linear.x = 1.0
            cmd.angular.z = 0.0

        self.cmd_pub.publish(cmd)


def main(args=None):

    rclpy.init(args=args)

    node = UltrasonicThreshold()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()