import cv2
import sys
import threading
import time
from ultralytics import YOLO
from .config import save_config, load_current_config

SWAP_MISS_FRAMES = 30


def open_camera(index):
    backend = cv2.CAP_DSHOW if sys.platform == "win32" else cv2.CAP_ANY
    return cv2.VideoCapture(index, backend)

camera = None
display_thread = None
display_event = threading.Event()
model = None
detect_classes = None
detect_event = threading.Event()
swap_event = threading.Event()
swap_target_ids = []
swap_camera_index = 1
miss_frames = 0


def display_loop():
    global camera
    while display_event.is_set() and camera is not None:
        try:
            ret, frame = camera.read()
            if ret:
                if detect_event.is_set():
                    results = model(frame, classes=detect_classes, verbose=False)
                    if swap_event.is_set():
                        check_swap(results[0])
                    frame = results[0].plot()
                cv2.imshow("ChurchSwap", frame)
                cv2.waitKey(1)
        except:
            pass
        time.sleep(0.001)


def check_swap(result):
    global camera, miss_frames
    if any(int(cls) in swap_target_ids for cls in result.boxes.cls):
        miss_frames = 0
        return
    miss_frames += 1
    if miss_frames < SWAP_MISS_FRAMES:
        return
    camera.release()
    camera = open_camera(swap_camera_index)
    stop_detect()
    stop_swap()


def open_cv():
    global camera
    if camera is None:
        camera = open_camera(0)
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


def start_detect():
    global model, detect_classes
    if detect_event.is_set():
        return "Detection already active"
    config = load_current_config()
    model = YOLO(config["YOLO_MODEL"])
    wanted = [name.strip() for name in config["YOLO_CLASSES"].split(",")] + [config["SWAP_TARGET"]]
    detect_classes = [i for i, name in model.names.items() if name in wanted]
    detect_event.set()
    save_config({"YOLO_ACTIVE": "true"})
    return "Success"


def stop_detect():
    if detect_event.is_set():
        detect_event.clear()
        save_config({"YOLO_ACTIVE": "false"})
        return "Success"
    return "Already stopped"


def start_swap():
    global swap_target_ids, swap_camera_index, miss_frames
    if camera is None:
        return "Camera not open"
    if swap_event.is_set():
        return "Swapper already active"
    config = load_current_config()
    stop_detect()
    start_detect()
    target = config["SWAP_TARGET"]
    swap_target_ids = [i for i, name in model.names.items() if name == target]
    if not swap_target_ids:
        return f"Unknown target: {target}"
    swap_camera_index = int(config["SWAP_CAMERA"])
    miss_frames = 0
    if not display_event.is_set():
        start_display()
    swap_event.set()
    save_config({"SWAP_ACTIVE": "true"})
    return "Success"


def stop_swap():
    if swap_event.is_set():
        swap_event.clear()
        save_config({"SWAP_ACTIVE": "false"})
        return "Success"
    return "Already stopped"


def close_cv():
    global camera, display_event
    if camera is not None:
        display_event.clear()
        detect_event.clear()
        swap_event.clear()
        camera.release()
        camera = None
        save_config({"CAMERA_OPEN": "false", "DISPLAY_ACTIVE": "false", "YOLO_ACTIVE": "false", "SWAP_ACTIVE": "false"})
        return "Success"
    return "Already closed"
