import serial
import cv2
import mediapipe as mp
import time
import math
import os

def find_distance(x1, y1, x2, y2):
    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distance


def find_brightness(distance):
    brightness = ((distance - 20) / 80) * 100

    if brightness < 0:
        brightness = 0

    elif brightness > 100:
        brightness = 100

    return brightness


BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
    model_asset_path=os.path.join(
    os.path.dirname(__file__),
    "hand_landmarker.task"
)
),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1
)

landmarker = HandLandmarker.create_from_options(options)

connections = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17)
]

wCam, hCam = 640, 480
pTime = 0
circle_brightness = 0

camera = cv2.VideoCapture(0)
camera.set(3, wCam)
camera.set(4, hCam)


ser = serial.serial_for_url(
    "rfc2217://localhost:4000",
    baudrate=115200,
    timeout=1
)

last_sent_brightness = -1


try:
    while camera.isOpened():

        ret, frame = camera.read()
        frame = cv2.flip(frame, 1)

        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime


        cv2.putText(frame, f'FPS: {int(fps)}', (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)


        if not ret:
            break

        height, width, channels = frame.shape

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        timestamp = int(time.time() * 1000)

         

        result = landmarker.detect_for_video(
            mp_image, timestamp
        )

        if result.hand_landmarks:

            for hand in result.hand_landmarks:
                coordinates = []

                thumb = hand[4]
                index = hand[8]

                thumb_x = int(thumb.x * width)
                thumb_y = int(thumb.y * height)

                index_x = int(index.x * width)
                index_y = int(index.y * height)

                distance = find_distance(
                    thumb_x, thumb_y,
                    index_x, index_y
                )

                brightness = find_brightness(distance)
                circle_brightness = brightness

                brightness_value = int(brightness)

                if brightness_value != last_sent_brightness:
                    ser.write(f"{brightness_value}\n".encode())
                    last_sent_brightness = brightness_value

                # Check if fingertips are touching
                if distance <= 20:
                    color = (0, 255, 255)
                else:
                    color = (0, 255, 0)

                # Draw line connecting fingertips
                cv2.line(
                    frame,
                    (thumb_x, thumb_y),
                    (index_x, index_y),
                    color, 3
                )

                # Draw fingertip landmarks
                cv2.circle(frame, (thumb_x, thumb_y), 8, color, -1)
                cv2.circle(frame, (index_x, index_y), 8, color, -1)

                # Display distance and brightness
                cv2.putText(
                    frame, f"Distance: {distance:.2f} px",
                    (10, 70), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2
                )

                cv2.putText(
                    frame, f"Brightness: {brightness:.1f}%",
                    (10, 105), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2
                )

                for landmark_id, landmark in enumerate(hand):

                    cx = int(landmark.x * width)
                    cy = int(landmark.y * height)

                    cz = landmark.z

                    coordinates.append((cx, cy, cz))
           

                    cv2.circle(
                        frame, (cx, cy), 5, (0, 255, 0), -1
                    )
                print(*coordinates)

                for connection in connections:

                    start = connection[0]
                    end = connection[1]

                    x1 = int(hand[start].x * width)
                    y1 = int(hand[start].y * height)

                    x2 = int(hand[end].x * width)
                    y2 = int(hand[end].y * height)

                    cv2.line(
                        frame, (x1, y1), (x2, y2),
                        (255, 0, 0), 2
                    )

        # Draw brightness-controlled circle
        circle_color = int((circle_brightness / 100) * 255)

        cv2.circle(
            frame, (550, 100), 40,
            (circle_color, circle_color, circle_color), -1
        )

        cv2.imshow("Hand Tracking", frame)

        if cv2.waitKey(1) == ord('q'):
            break

finally:
    ser.close()
    camera.release()
    landmarker.close()
    cv2.destroyAllWindows()