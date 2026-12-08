<!--
SPDX-FileCopyrightText: 2026 Tomoya-86
SPDX-License-Identifier: BSD-3-Clause
-->

# tz_clock_server

ROS 2 Jazzy (`ament_python`) package that periodically publishes current UTC and JST times and provides a service returning UTC, JST, and EST times.

## Nodes & Interfaces

- **`world_clock_pub`**: Publishes current UTC and JST timestamps every second to `/world_time` (`std_msgs/msg/String`).
- **`tz_converter_srv`**: Provides `/get_world_times` (`std_srvs/srv/Trigger`), returning formatted UTC, JST, and EST timestamps in `message`.

## Build & Run

cd ~/ros2_ws
colcon build --packages-select tz_clock_server --symlink-install
source install/setup.bash
ros2 launch tz_clock_server world_clock.launch.py

In another terminal (with ROS 2 Jazzy and workspace sourced):

ros2 topic echo --once /world_time
ros2 service call /get_world_times std_srvs/srv/Trigger "{}"

## Test

bash ~/ros2_ws/src/tz_clock_server/test/test.bash

## License

This repository is licensed under the BSD-3-Clause License. See the SPDX headers in each source file for details.
