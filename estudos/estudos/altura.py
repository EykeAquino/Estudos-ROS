import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32 #https://docs.ros.org/en/rolling/p/std_msgs/ 

class altura(Node):
    def __init__(self):
        super().__init__('altura_node') #Nome dentro da rede ROS
        self.publisher_ = self.create_publisher(Int32, '/altura', 10)
        self.timer = self.create_timer(2.0, self.enviar_altura)
        self.angulo = 90

    def enviar_altura(self):
        msg = Int32()
        msg.data = self.angulo
        self.publisher_.publish(msg)
        self.get_logger().info(f'Altura = {msg.data}')
        self.angulo = 30 if self.angulo == 90 else 90 #alterna enre 30 e 90 graus


def main(args=None):
    rclpy.init(args=args) #INICIANDO O ROS
    node = altura()
    rclpy.spin(node)
    node.destroy_node() #Destroi o node ao apertar ctrl + c
    rclpy.shutdown() #Destroi o node ao apertar ctrl + c


if __name__ == '__main__':
    main()