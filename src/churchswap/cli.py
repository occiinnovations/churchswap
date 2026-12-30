import sys
import requests
from .config import load_current_config, edit_config_cli


def hub():
    if len(sys.argv) < 2:
        return

    command = sys.argv[1].lower()
    config = load_current_config()

    if command == "on":
        from .main import app
        import uvicorn
        uvicorn.run(app, host=config["API_HOST"], port=int(config["API_PORT"]))

    elif command == "off":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/off")
        except:
            pass

    elif command == "config":
        edit_config_cli()


def cam():
    if len(sys.argv) < 2:
        return

    command = sys.argv[1].lower()
    config = load_current_config()

    if command == "on":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/command/on")
        except:
            pass

    elif command == "off":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/command/off")
        except:
            pass


def window():
    if len(sys.argv) < 2:
        return

    command = sys.argv[1].lower()
    config = load_current_config()

    if command == "on":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/command/detect")
        except:
            pass

    elif command == "off":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/command/nodetect")
        except:
            pass


def detect():
    if len(sys.argv) < 2:
        return

    command = sys.argv[1].lower()
    config = load_current_config()

    if command == "on":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/command/detect_on")
        except:
            pass

    elif command == "off":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/command/detect_off")
        except:
            pass


def swap():
    if len(sys.argv) < 2:
        return

    command = sys.argv[1].lower()
    config = load_current_config()

    if command == "on":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/command/swap_on")
        except:
            pass

    elif command == "off":
        try:
            requests.post(f"http://localhost:{config['API_PORT']}/command/swap_off")
        except:
            pass


if __name__ == "__main__":
    pass
