# SPDX-FileCopyrightText: 2026 Tomoya-86
# SPDX-License-Identifier: BSD-3-Clause

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class WorldClockPub(Node):
    def __init__(self):
        super().__init__('world_clock_pub')
        self.pub = self.create_publisher(String, '/world_time', 10)
        self.create_timer(1.0, self.cb)

    def cb(self):
        now_utc = datetime.now(timezone.utc)
        now_jst = now_utc.astimezone(ZoneInfo('Asia/Tokyo'))
        msg = String()
        msg.data = (
            f'UTC={now_utc.strftime("%Y-%m-%d %H:%M:%S")} | '
            f'JST={now_jst.strftime("%Y-%m-%d %H:%M:%S")}'
        )
        self.pub.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = WorldClockPub()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
