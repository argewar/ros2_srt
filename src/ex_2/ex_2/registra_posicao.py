import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
import math

class RegistraPosicao(Node):
    def __init__(self):
        super().__init__('registra_posicao')
        self.subscription = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.posicao_callback,
            10
        )
        self.get_logger().info('Assinando /turtle1/pose')

    def posicao_callback (self, msg: Pose):
        x = msg.x
        y = msg.y
        radianos = msg.theta
        graus = math.degrees(radianos) #transforma de radianos para graus
#mostra os valores
        
        self.get_logger().info(
            print("Posição: x={:.2f}, y={:.2f}, Orientação={:.1f}°".format(x, y, graus))
        )

def main(args=None):
    rclpy.init(args=args)
    node = RegistraPosicao()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()