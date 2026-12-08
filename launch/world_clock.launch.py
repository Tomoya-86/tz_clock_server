# SPDX-FileCopyrightText: 2026 Tomoya-86
# SPDX-License-Identifier: BSD-3-Clause

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tz_clock_server',
            executable='world_clock_pub',
            name='world_clock_pub',
        ),
        Node(
            package='tz_clock_server',
            executable='tz_converter_srv',
            name='tz_converter_srv',
        ),
    ])
