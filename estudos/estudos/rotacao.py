import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32 #https://docs.ros.org/en/rolling/p/std_msgs/ 

class rotacao(Node): #Herdando o node do ros
    def __init__(self):
        super().__init__('rotacao_node') #Registrar o node dentro da da rede ROS
        self.publisher_ = self.create_publisher(Int32, '/rotacao', 10) #Cria um publisher q so aceita 32, nome de rotacao, ate 10 msg
        self.timer = self.create_timer(2.0, self.enviar_rotacao) #Temporarizador que vai chamar a funcao rotacao
        self.angulo = 0 #Atributo da variavel interna do node, para guardar o estado atual do angulo

    def enviar_rotacao(self):
        msg = Int32()
        msg.data = self.angulo #Coloca o valor do self.angulo dentro da data da msg
        self.publisher_.publish(msg) #Envia a msg para /rotacao
        self.get_logger().info(f'Giro = {msg.data}') #MSG informativa, usando o terminal do ros simples
        self.angulo = (self.angulo + 45) #numero de teste


def main(args=None):
    rclpy.init(args=args) #INICIANDO O ROS
    node = rotacao() #Objeto na memoria
    rclpy.spin(node) #loop do node
    node.destroy_node() #Destroi o node ao apertar ctrl + c
    rclpy.shutdown() #Destroi o node ao apertar ctrl + c

if __name__ == '__main__':
    main()