import rclpy
from rclpy.node import Node

class OlaNo(Node):
    def __init__(self):
        super().__init__('ola_no')  # nome do nó
        self.get_logger().info('Olá, ROS2!rodando pra cacete!')

def main(args=None):
    rclpy.init(args=args)      # inicializa o ROS2
    node = OlaNo()         # cria o nó
    rclpy.spin(node)           # mantém o nó ativo
    node.destroy_node()        # destrói o nó quando parar
    rclpy.shutdown()           # encerra o ROS2

if __name__ == '__main__':
    main()
