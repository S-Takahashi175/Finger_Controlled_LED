import serial

ser = serial.serial_for_url(
    "rfc2217://localhost:4000",
    baudrate=115200,
    timeout=1
)

while True:
    brightness = input("Enter brightness (0-100): ")

    if brightness == "exit":
        break

    ser.write((brightness + "\n").encode())

    response = ser.readline().decode().strip()

    print("Arduino received:", response)

ser.close()