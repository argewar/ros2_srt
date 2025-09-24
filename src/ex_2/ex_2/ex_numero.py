import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class PublicaNumeros (Node):
    def __init__(self):
        super().__init__('publica_numeros')
        self.publisher_ = self.create_publisher(Int32, 'numeros', 10)
        self.i = 1  # publica a cada 1 segundo
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = Int32()
        msg.data = self.i
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publicando numero: "{msg.data}"')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    node = PublicaNumeros()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
