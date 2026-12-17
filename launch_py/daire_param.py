import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParam(Node):
    def __init__(self):
        super().__init__('daire_param')

        self.declare_parameter('hiz', 1.0)
        self.declare_parameter('acisal_hiz', 1.0)

        self.pub = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.hareket)

        self.get_logger().info('Daire hareketi baslatildi.')

    def hareket(self):
        mesaj = Twist()
        mesaj.linear.x = self.get_parameter('hiz').value
        mesaj.angular.z = self.get_parameter('acisal_hiz').value

        self.pub.publish(mesaj)


def main(args=None):
    rclpy.init(args=args)
    node = DaireParam()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()