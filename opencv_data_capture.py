import time
import cv2
import mediapipe as mp

def stream_webcam(hand_landmarker: mp.tasks.vision.HandLandmarker, camera_index: int = 0, get_latest=None):
    cap = cv2.VideoCapture(camera_index)
    last_timestamp_ms = -1
    try:
        while cap.isOpened():
            ok, bgr_frame = cap.read()
            if not ok:
                break
            rgb_frame = cv2.cvtColor(bgr_frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
            timestamp_ms = time.monotonic_ns() // 1_000_000
            if timestamp_ms <= last_timestamp_ms:
                timestamp_ms = last_timestamp_ms + 1
            last_timestamp_ms = timestamp_ms
            hand_landmarker.detect_async(mp_image, timestamp_ms)

            result = get_latest() if get_latest else None
            if result:
                h, w = bgr_frame.shape[:2]
                for hand in result.hand_landmarks:
                    for lm in hand:
                        cv2.circle(bgr_frame, (int(lm.x * w), int(lm.y * h)), 4, (0, 255, 0), -1)

            cv2.imshow("Hands", bgr_frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()