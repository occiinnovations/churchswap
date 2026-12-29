import cv2
import threading
import time
from .config import save_config

camera = None
display_thread = None
display_event = threading.Event()


def display_loop():
    global camera
    while display_event.is_set() and camera is not None:
        try:
            ret, frame = camera.read()
            if ret:
                cv2.imshow("ChurchSwap", frame)
                cv2.waitKey(1)
        except:
            pass
        time.sleep(0.001)


def open_cv():
    global camera
    if camera is None:
        camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        save_config({"CAMERA_OPEN": "true"})
        return "Success"
    return "Already open"


def start_display():
    global camera, display_thread, display_event
    if camera is None:
        return "Camera not open"
    if display_event.is_set():
        return "Display already active"
    display_event.set()
    display_thread = threading.Thread(target=display_loop, daemon=True)
    display_thread.start()
    save_config({"DISPLAY_ACTIVE": "true"})
    return "Success"


def stop_display():
    global display_event
    if display_event.is_set():
        display_event.clear()
        save_config({"DISPLAY_ACTIVE": "false"})
        return "Success"
    return "Already stopped"


def close_cv():
    global camera, display_event
    if camera is not None:
        display_event.clear()
        camera.release()
        camera = None
        save_config({"CAMERA_OPEN": "false", "DISPLAY_ACTIVE": "false"})
        return "Success"
    return "Already closed"
