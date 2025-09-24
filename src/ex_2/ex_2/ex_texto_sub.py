import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, String

class ExTextoSub(Node):
    def __init__(self):
        super().__init__('ex_texto_sub')
        self.subscription = self.create_subscription(
            String,
            'mensagens',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg: str):
        self.get_logger().info(f'Recebido: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = ExTextoSub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()