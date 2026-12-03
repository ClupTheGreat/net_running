from fontTools.varLib.mutator import curr
import gesture_recongnistion
import mediapipe as mp
import opencv_data_capture
from collections import deque
import pyautogui
import time
import keyboard

pyautogui.PAUSE = 0
pyautogui.MINIMUM_DURATION = 0
pyautogui.MINIMUM_SLEEP= 0

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

latest = {"result": None}

list_of_frames = deque()
time_stamps = deque()

starting_time = None
last_gesture = 'None'
last_gesture_time = 0

def switch_screens(current_gesture):
    pyautogui.keyDown('win')
    pyautogui.keyDown('shift')
    pyautogui.keyDown(f'{current_gesture}')
    time.sleep(0.01)
    pyautogui.keyUp('win')
    pyautogui.keyUp('shift')
    pyautogui.keyUp(f'{current_gesture}')

def minimize_tab(current_gesture):
    pyautogui.keyDown('win')
    pyautogui.keyDown(f'{current_gesture}')
    time.sleep(0.01)
    pyautogui.keyUp('win')
    pyautogui.keyUp(f'{current_gesture}')

def scroll_down(current_gesture):
    pyautogui.keyDown('pagedown')
    pyautogui.keyUp('pagedown')

def on_result(result, output_image: mp.Image, timestamp_ms: int):
    global starting_time
    global last_gesture
    global last_gesture_time
    cooldown_time = 200
    latest["result"] = result
    start_gesture = False
    # print(f"Detected {result.hand_landmarks[0][8].x} hand(s) at {timestamp_ms} ms")
    # print(result)

    # if count == 0:
        # count+=1
        # list_of_frames.append(result.hand_landmarks)
    
    if not starting_time:
        starting_time = timestamp_ms

    if len(result.hand_landmarks) >=1:
        list_of_frames.append(result.hand_landmarks)
        time_stamps.append(timestamp_ms)

    if timestamp_ms - starting_time >= 100:
        start_gesture = True

    if start_gesture and len(time_stamps) > 2:
        # detect gestures
        current_gesture = gesture_recongnistion.swipe_gesture(landmarks_1=list_of_frames[0],t1=time_stamps[0], landmarks_2=list_of_frames[-1], t2=time_stamps[-1])
        minimise_gesture = gesture_recongnistion.minimize_gesture(landmarks_1=list_of_frames[0],t1=time_stamps[0], landmarks_2=list_of_frames[-1], t2=time_stamps[-1])
        scroll_gesture = gesture_recongnistion.scroll_gesture(landmarks_1=list_of_frames[0],t1=time_stamps[0], landmarks_2=list_of_frames[-1], t2=time_stamps[-1])

        # managing timeouts
        list_of_frames.popleft()
        time_stamps.popleft()
        list_of_frames.pop()
        time_stamps.pop()
        if current_gesture != 'None' and current_gesture != 'none' and current_gesture != None and current_gesture != last_gesture and time_stamps[0] - last_gesture_time > cooldown_time:
            # print("hello world")
            pyautogui.keyDown('win')
            pyautogui.keyDown('shift')
            pyautogui.keyDown(f'{current_gesture}')
            time.sleep(0.01)
            pyautogui.keyUp('win')
            pyautogui.keyUp('shift')
            pyautogui.keyUp(f'{current_gesture}')
            print(time_stamps[0],last_gesture_time,cooldown_time, time_stamps[0]-last_gesture_time)
            last_gesture_time = time_stamps[-1]
            switch_screens(current_gesture)
            last_gesture = f'{current_gesture}'
            print(current_gesture)
        elif minimise_gesture != 'None' and minimise_gesture != 'none' and minimise_gesture != None and minimise_gesture != last_gesture and time_stamps[0] - last_gesture_time > cooldown_time:
            last_gesture_time = time_stamps[-1]
            minimize_tab(minimise_gesture)
            last_gesture = f'{minimise_gesture}'
            print(minimise_gesture)
        elif scroll_gesture != 'None' and scroll_gesture != 'none' and minimise_gesture != None and minimise_gesture != last_gesture and time_stamps[0] - last_gesture_time > cooldown_time:
            last_gesture_time = time_stamps[-1]
            scroll_down(scroll_gesture)
            last_gesture = f'{scroll_gesture}'
            print(scroll_gesture)
            

        else:
            last_gesture = 'None'
    
    # if len(result.hand_landmarks) != 0:
    #     list_of_frames.append(result.hand_landmarks)
    #     time_stamps.append(timestamp_ms)

    # if len(result.hand_landmarks) != 0:
    #     current_gesture = gesture_recongnistion.swipe_gesture(landmarks_1=list_of_frames[0],t1=time_stamps[0], landmarks_2=list_of_frames[1], t2=time_stamps[1])
    #     print(current_gesture)
    # list_of_frames.clear()
    # time_stamps.clear()


options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=VisionRunningMode.LIVE_STREAM,
    num_hands=2,
    result_callback=on_result,
)

with HandLandmarker.create_from_options(options) as landmarker:
    opencv_data_capture.stream_webcam(landmarker, get_latest=lambda: latest["result"])