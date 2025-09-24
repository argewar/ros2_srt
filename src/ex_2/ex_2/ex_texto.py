import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ExTexto(Node):
    def __init__(self):
        super().__init__('ex_texto')
        self.publisher_ = self.create_publisher(String, 'mensagens', 10)

    def run(self):
        while rclpy.ok():
            frase = input("Digite a mensagem: ")
            msg = String()
            msg.data = frase
            self.publisher_.publish(msg)
            self.get_logger().info(f'Publicando: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    node = ExTexto()
    node.run()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

