from dotenv import load_dotenv, set_key
from pathlib import Path
import os

CONFIG_DIR = Path.home() / ".churchswap"
CONFIG_DIR.mkdir(exist_ok=True)
CONFIG_FILE = CONFIG_DIR / ".env"

DEFAULTS = {
    "API_HOST": "0.0.0.0",
    "API_PORT": "8001",
    "CAMERA_OPEN": "false",
    "DISPLAY_ACTIVE": "false",
    "YOLO_ACTIVE": "false",
    "YOLO_CLASSES": "person",
    "YOLO_MODEL": str(Path(__file__).resolve().parent.parent / "models" / "yolov8n.pt"),
    "SWAP_ACTIVE": "false",
    "SWAP_TARGET": "person",
    "SWAP_CAMERA": "1",
}


def load_current_config():
    if not os.path.exists(CONFIG_FILE):
        save_config(DEFAULTS)

    load_dotenv(CONFIG_FILE, override=True)
    for key in DEFAULTS.keys():
        if os.getenv(key) is None:
            set_key(CONFIG_FILE, key, DEFAULTS[key])

    result = {}
    for key in DEFAULTS.keys():
        result[key] = os.getenv(key, DEFAULTS[key])
    return result


def save_config(updated):
    for key, value in updated.items():
        set_key(CONFIG_FILE, key, str(value))


def edit_config_cli():
    current = load_current_config()
    for key, value in current.items():
        print(f"{key}: {value}")
    choice = input("\nEnter which one you'd like to change: ").strip()
    if choice not in current:
        print(f"'{choice}' invalid")
        return
    new_value = input(f"Enter new value for {choice}: ").strip()
    save_config({choice: new_value})
    print(f"Updated {choice}!")
