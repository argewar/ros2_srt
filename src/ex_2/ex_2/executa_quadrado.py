import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time
import math

class ExecutaQuadrado (Node):
    def __init__(self):
        super().__init__('executa_quadrado')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

    def desenhaquadrado(self):
        andar = Twist()
        virar = Twist()

        #velocidade liner (x) e velocidade angular (z)
        andar.linear.x = 3.0
        virar.angular.z = math.radians(90)

        for rotacao in range(4):
            self.publisher.publish(andar)
            time.sleep(3)
            parada = Twist()
            self.publisher.publish(parada)
            time.sleep(1)

            self.publisher.publish(virar)
            time.sleep(1)
            parada = Twist()
            self.publisher.publish(parada)
            time.sleep(1)
     
        self.get_logger().info(f'Quadrado finalizado')

def main(args=None):
    rclpy.init(args=args)
    node = ExecutaQuadrado()
    node.desenhaquadrado()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()