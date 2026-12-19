from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'clawdrown_perception'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
        (
            os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shafaq',
    maintainer_email='shafaqmandha@gmail.com',
    description='RGB-D camera based object detection for Clawdrown',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'ball_detector = clawdrown_perception.ball_detector:main',
        ],
    },
)
