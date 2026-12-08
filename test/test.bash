#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Tomoya-86
# SPDX-License-Identifier: BSD-3-Clause

set -eo pipefail

WS_DIR="${COLCON_WS:-$HOME/ros2_ws}"

set +u
source /opt/ros/jazzy/setup.bash
source "$WS_DIR/install/setup.bash"
set -u

ros2 launch tz_clock_server world_clock.launch.py > /tmp/world_clock_launch.log 2>&1 &
LAUNCH_PID=$!

cleanup() {
  kill "$LAUNCH_PID" 2>/dev/null || true
  wait "$LAUNCH_PID" 2>/dev/null || true
}
trap cleanup EXIT

sleep 3

TOPIC_OUT=$(timeout 5 ros2 topic echo --once /world_time)
echo "$TOPIC_OUT"
echo "$TOPIC_OUT" | grep -q "UTC="
echo "$TOPIC_OUT" | grep -q "JST="

SRV_OUT=$(timeout 5 ros2 service call /get_world_times std_srvs/srv/Trigger "{}")
echo "$SRV_OUT"
echo "$SRV_OUT" | grep -q "success=True"
echo "$SRV_OUT" | grep -q "EST="
