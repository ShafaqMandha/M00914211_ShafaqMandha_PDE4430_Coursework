from setuptools import find_packages, setup

package_name = 'clawdrown_teleop'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shafaq',
    maintainer_email='shafaqmandha@gmail.com',
    description='Keyboard teleoperation for the Clawdrown mobile robot',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'teleop_node = clawdrown_teleop.teleop_node:main',
        ],
    },
)
