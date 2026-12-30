#include <Servo.h>

Servo servoGiro;
Servo servoAltura; // Estava servoRotacao

void setup() {
  Serial.begin(115200);
  servoGiro.attach(9);    // s minúsculo
  servoAltura.attach(10);
  servoGiro.write(0);     // Posicao inicial
  servoAltura.write(90);  // Posicao inicial
}

void loop() {
  if (Serial.available() > 0) { // Faltava abrir essa chave {
    String comando = Serial.readStringUntil('\n');
    comando.trim(); // limpar espacos vazios

    if (comando.startsWith("G:")) { // ver se inicia com G, se sim, GIRO
      int angulo = constrain(comando.substring(2).toInt(), 0, 180);
      servoGiro.write(angulo);
    }
    else if (comando.startsWith("A:")) { // ver se inicia com A, se sim, ALTURA
      int angulo = constrain(comando.substring(2).toInt(), 0, 180);
      servoAltura.write(angulo);
    }
  }
}