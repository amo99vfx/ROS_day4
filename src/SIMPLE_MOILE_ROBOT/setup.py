from glob import glob
import os
from pathlib import Path

from setuptools import find_packages, setup

package_name = 'SIMPLE_MOILE_ROBOT'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
    ('share/ament_index/resource_index/packages',
        ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
    (os.path.join('share', package_name, 'launch'),
        glob('launch/*.py')),
    (os.path.join('share', package_name, 'urdf'),
        glob('urdf/*')),
    (os.path.join('share', package_name, 'rviz'),
        glob('rviz/*')),
],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='bnmit',
    maintainer_email='vfx2977studio@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "controller = SIMPLE_MOILE_ROBOT.ddr:main",
            'ultra_threshold = SIMPLE_MOILE_ROBOT.ultra_threshold:main'
        ],
    },
)
