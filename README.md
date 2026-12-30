# Estudos ROS 2 — Controle de Servos com Arduino

Projeto de estudo em **ROS 2 (Lyrical)** com Python (`rclpy`) para simular e controlar dois servo motores (rotação e altura) via comunicação serial com Arduino.

## Arquitetura do Sistema

O sistema é dividido em três nós independentes que se comunicam por tópicos usando mensagens `std_msgs/msg/Int32`:

- **`rotacao_node` (`rotacao.py`)**: publica ângulos no tópico `/rotacao` a cada 2 segundos (`0, 45, 90...`).
- **`altura_node` (`altura.py`)**: publica ângulos no tópico `/altura` a cada 2 segundos, alternando entre `90` e `30`.
- **`controlador` (`controlador.py`)**: se inscreve nos tópicos `/rotacao` e `/altura`, converte os valores para o protocolo serial (`G:<angulo>\n` e `A:<angulo>\n`) e prepara o envio para o Arduino.

```text
[rotacao_node] --(/rotacao)--> 
                                [controlador] --(Serial USB)--> [Arduino / Servos]
[altura_node]  --(/altura)--->
