# Finger-Controlled LED

A hand-tracking project that allows you to control an LED's brightness using the distance between your thumb and index finger.

The project uses Python, OpenCV, and MediaPipe to detect hand landmarks and calculate the distance between two fingertips. The calculated distance is converted into a brightness percentage and sent to an Arduino Uno through serial communication.

## Features

- Real-time hand tracking using a webcam.
- Finger distance calculation using MediaPipe landmarks.
- Automatic brightness calculation based on fingertip distance.
- Live display of distance and brightness values.
- Serial communication between Python and Arduino.
- LED brightness control using PWM.

## How It Works

1. The webcam captures video of the user's hand.
2. MediaPipe detects the hand landmarks.
3. Python identifies the thumb tip (landmark 4) and index finger tip (landmark 8).
4. The distance between the fingertips is calculated.
5. The distance is converted into a brightness percentage.
6. Python sends the brightness value to the Arduino.
7. The Arduino converts the percentage into a PWM value and adjusts the LED brightness.

## Brightness Mapping

| Finger Distance    | LED Brightness |
| ------------------ | -------------- |
| 20 pixels or less  | 0%             |
| 60 pixels          | 50%            |
| 100 pixels or more | 100%           |

## Project Structure

```text
Finger-Controlled-LED/
│
├── python/
│   ├── HandDetection.py
│   ├── hand_landmarker.task
│   └── test_serial.py
│
├── src/
│   └── main.cpp
│
├── include/
├── lib/
├── test/
│
├── diagram.json
├── platformio.ini
├── wokwi.toml
├── requirements.txt
├── .gitignore
└── README.md
```

## Hardware and Simulation

- Arduino Uno
- LED
- 330Ω resistor
- Wokwi Arduino simulator

The LED is connected to digital pin 9, which supports PWM, and GND.

## Software Requirements

- Python 3
- OpenCV
- MediaPipe
- PySerial
- Visual Studio Code
- PlatformIO IDE extension
- Wokwi Simulator extension

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/S-Takahashi175/Finger_Controlled_LED
```

### 2. Install Python Dependencies

From the project root directory, run:

```bash
pip install -r requirements.txt
```

### 3. Start the Arduino Simulation

1. Open the project folder in Visual Studio Code.
2. Build the Arduino project using PlatformIO.
3. Start the Wokwi simulator.

### 4. Run the Python Script

From the project root directory, run:

```bash
python python/HandDetection.py
```

Ensure the Wokwi simulator is running before starting the Python script.

## Serial Communication

The project uses RFC2217 serial communication to connect Python to the Wokwi simulator.

- Port: `4000`
- Baud rate: `115200`

## Author

Ogundele Samuel Adebayo

---S-Takahashi
