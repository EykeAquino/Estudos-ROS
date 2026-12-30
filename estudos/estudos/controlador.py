import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
import serial #Biblioteca comunicao com o arduiono

class controlador(Node): #CLASSE CONTROLADOR (NODE)
    def __init__(self):
        super().__init__('controlador')

        self.ser = serial.Serial('/dev/ttyACM0', 115200, timeout=1) # Abre a conexão USB com o Arduino (troque '/dev/ttyACM0' se a porta for outra, ex: '/dev/ttyUSB0')
        self.sub_rotacao = self.create_subscription( ### subscriber que vai ficar 'ouvindo' o /rotacao 
        Int32, '/rotacao', self.callback_giro, 10 ### tamanho definido em 10
        ) 
        self.sub_altura = self.create_subscription( ### subscriber que vai ficar 'ouvindo' o /altura
            Int32, '/altura', self.callback_altura, 10 ### tamanho definido em 10
        )

    def callback_giro(self, msg): ## EXERCUTA QUANDO A MSG CHEGA
        comando = f'G:{msg.data}\n'
        self.get_logger().info(f'Mandando pro Arduino -> {comando.strip()}')
        self.ser.write(comando.encode()) # Converte a string em bytes e envia pela serial pro Arduino
    def callback_altura(self, msg): ## EXERCUTA QUANDO A MSG CHEGA
        comando = f'A:{msg.data}\n'
        self.get_logger().info(f'Mandando pro Arduino -> {comando.strip()}')
        self.ser.write(comando.encode()) # Converte a string em bytes e envia pela serial pro Arduino

def main(args=None):
    rclpy.init(args=args)
    node = controlador()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()