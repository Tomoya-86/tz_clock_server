# SPDX-FileCopyrightText: 2026 Tomoya-86
# SPDX-License-Identifier: BSD-3-Clause

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger


class TzConverterSrv(Node):
    def __init__(self):
        super().__init__('tz_converter_srv')
        self.srv = self.create_service(Trigger, '/get_world_times', self.handle_request)
        self.get_logger().info('Service /get_world_times ready.')

    def handle_request(self, request, response):
        del request
        now_utc = datetime.now(timezone.utc)
        now_jst = now_utc.astimezone(ZoneInfo('Asia/Tokyo'))
        now_est = now_utc.astimezone(ZoneInfo('America/New_York'))
        response.success = True
        response.message = (
            f'UTC={now_utc.strftime("%Y-%m-%d %H:%M:%S")} | '
            f'JST={now_jst.strftime("%Y-%m-%d %H:%M:%S")} | '
            f'EST={now_est.strftime("%Y-%m-%d %H:%M:%S")}'
        )
        self.get_logger().info(f'Responded: {response.message}')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = TzConverterSrv()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

