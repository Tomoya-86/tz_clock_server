# SPDX-FileCopyrightText: 2026 Tomoya-86
# SPDX-License-Identifier: BSD-3-Clause

from glob import glob
import os
from setuptools import find_packages, setup

package_name = 'tz_clock_server'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Tomoya-86',
    maintainer_email='tomoya@example.com',
    description='ROS 2 package publishing world times and providing timezone lookup service.',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'world_clock_pub = tz_clock_server.world_clock_pub:main',
            'tz_converter_srv = tz_clock_server.tz_converter_srv:main',
        ],
    },
)
