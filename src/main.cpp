#include <Arduino.h>

int ledPin = 9;
int brightness = 0;

void setup() {
  pinMode(ledPin, OUTPUT);

  Serial.begin(115200);
}

void loop() {

  if (Serial.available() > 0) {

    String input = Serial.readStringUntil('\n');

    brightness = input.toInt();

    brightness = constrain(brightness, 0, 100);

    int pwmValue = map(brightness, 0, 100, 0, 255);

    analogWrite(ledPin, pwmValue);

    Serial.println(brightness);
  }
}
