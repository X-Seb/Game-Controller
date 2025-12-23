#include <Arduino.h>

// Joystick
int pinSW = 3;
int pinVRx = A4;
int pinVRy = A5;

int posX = 0;
int posY = 0;
int SW = 0;

unsigned long timeOfLastLoop = 0;
const int LOOP_DELAY = 25;

void setup() {
  Serial.begin(9600);
  pinMode(pinSW, INPUT_PULLUP);
}

void loop() {
  if (millis() - timeOfLastLoop > LOOP_DELAY) {
  timeOfLastLoop = millis();

  posX = analogRead(pinVRx);
  posY = analogRead(pinVRy);
  SW = digitalRead(pinSW);

  Serial.print(posX);
  Serial.print(",");
  Serial.print(posY);
  Serial.print(",");
  Serial.println(SW);
  }
}