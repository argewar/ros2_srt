import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

#definição das variaveis globais
alvo_x = 0.0
alvo_y = 1.0
dist_minimo = 0.15
angulo_minimo = math.radians(15)
velocidade_linear = 2.0
velocidade_angular = 2.0

class ProcuraXy(Node):
    def __init__(self):
        super().__init__('procura_xy')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.subscription = self.create_subscription(Pose, '/turtle1/pose', self.finalizado, 10)
        self.chegou = False
        self.get_logger().info(f'Indo para ({alvo_x}, {alvo_y})')

    def finalizado(self, msg: Pose):
        if self.chegou:
            return

        diferenca_x, diferenca_y = alvo_x - msg.x, alvo_y - msg.y
        distancia = math.hypot(diferenca_x, diferenca_y)

        if distancia <= dist_minimo:
            self.publisher.publish(Twist())
            self.get_logger().info(
                print ('chegou no objetivo')
            )
            self.chegou = True
            return
        angulo_desejado = math.atan2(diferenca_x, diferenca_y)
        erro = angulo_desejado - msg.theta
                
        if abs(erro) > angulo_minimo:
            # desalinhado: gira com velocidade fixa no sentido do erro
            parada.angular.z = velocidade_angular if erro > 0 else -velocidade_angular
            parada.linear.x = 0.0
        else:
            # alinhado: anda reto
            parada.linear.x = velocidade_linear
            parada.angular.z = 0.0
        
        parada = Twist()
        self.publisher.publish(parada)
def main(args=None):
    rclpy.init(args=args)
    node = ProcuraXy()
    rclpy.spin(node)
    node.publisher.publish(Twist())
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
        
    

