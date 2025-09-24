import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class RecebeNumeros(Node):
    def __init__(self):
        super().__init__('recebe_numeros')
        self.subscription = self.create_subscription(
            Int32,
            'numeros',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg: Int32):
        multiplica = msg.data ** 2
        self.get_logger().info(f'Recebido: {msg.data} quadrado = {multiplica}')

def main(args=None):
    rclpy.init(args=args)
    node = RecebeNumeros()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
