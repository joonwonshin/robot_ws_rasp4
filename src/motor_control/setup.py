from setuptools import find_packages, setup

package_name = 'motor_control'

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
    maintainer='ubuntu',
    maintainer_email='ubuntu@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'motor_control_gps=motor_control.motor_control_gps:main',
            'motor_control_imu=motor_control.motor_control_imu:main',
            'stm_com=motor_control.stm_com:main',
            'uart=motor_control.uart:main',
            'stm_com_long=motor_control.stm_com_long:main',
            'motor_control_imu_walk=motor_control.motor_control_imu_walk:main',
            'motor_final=motor_control.motor_final:main',
            'stm_com_teleop=motor_control.stm_com_teleop:main',
            'motor_control=motor_control.motor_control:main',
            'stm_imu=motor_control.stm_imu:main',
        ],
    },
)
