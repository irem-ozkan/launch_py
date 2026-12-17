import os
import yaml

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    parametre_dosyasi = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'parametreler.yaml'
    )

    with open(parametre_dosyasi, 'r') as dosya:
        parametreler = yaml.safe_load(dosya)

    return LaunchDescription([
        DeclareLaunchArgument(
            'hiz1',
            default_value=str(parametreler['/kt1/daire_param']['ros__parameters']['hiz'])
        ),

        DeclareLaunchArgument(
            'hiz2',
            default_value=str(parametreler['/kt2/daire_param']['ros__parameters']['hiz'])
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1'
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2'
        ),

        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            parameters=[
                parametre_dosyasi,
                {'hiz': ParameterValue(LaunchConfiguration('hiz1'), value_type=float)}
            ]
        ),

        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            parameters=[
                parametre_dosyasi,
                {'hiz': ParameterValue(LaunchConfiguration('hiz2'), value_type=float)}
            ]
        )
    ])