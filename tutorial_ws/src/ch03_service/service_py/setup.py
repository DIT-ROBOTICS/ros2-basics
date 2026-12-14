from setuptools import setup

package_name = 'service_py'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='DIT Robotics',
    maintainer_email='dit@example.com',
    description='Chapter 3: services (Python)',
    license='MIT',
    entry_points={
        'console_scripts': [
            'server = service_py.server:main',
            'client = service_py.client:main',
            'slow_server = service_py.slow_server:main',
            'blocking_client = service_py.blocking_client:main',
            'async_client = service_py.async_client:main',
            'groups_client = service_py.groups_client:main',
        ],
    },
)
