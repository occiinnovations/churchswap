# ChurchSwap

FastAPI service for controlling camera capture and display. Designed as an independent module that integrates with [Nodary](https://github.com/occiinnovations/nodary).

## How It Works

ChurchSwap runs a FastAPI server that accepts commands and manages camera state. Commands come via CLI or HTTP. The server tracks camera and display state in `~/.churchswap/.env`.

## File Structure

```txt
src/churchswap/
├── main.py              # FastAPI server + endpoints
├── cli.py               # CLI entry points (hub, cam, window, detect, swap)
├── CS_controls.py       # Command dict mapping
├── CS_functions.py      # Camera, display, YOLO detection, camera swapper
├── config.py            # Config management
└── __init__.py
```

The YOLO model lives in `src/models/yolov8n.pt`.

## Install

```bash
pip install churchswap
```

## Usage

Start server:

```bash
cswap-hub on
```

Then in another terminal:

```bash
cswap-cam on            # open camera
cswap-window on         # start display
cswap-window off        # stop display
cswap-detect on         # start YOLO detection (boxes show in the window)
cswap-detect off        # stop YOLO detection
cswap-swap on           # watch for SWAP_TARGET, switch to SWAP_CAMERA when it leaves view
cswap-swap off          # stop the swapper
cswap-cam off           # close camera
cswap-hub off           # stop server
```

Edit config:

```bash
cswap-hub config
```

## HTTP

```bash
POST /command/on         # open camera
POST /command/off        # close camera
POST /command/detect     # show display
POST /command/nodetect   # hide display
POST /command/detect_on  # start YOLO detection
POST /command/detect_off # stop YOLO detection
POST /command/swap_on    # start the camera swapper
POST /command/swap_off   # stop the camera swapper
POST /off                # shutdown
```

## Configuration

Config file: `~/.churchswap/.env`

```env
API_HOST=0.0.0.0
API_PORT=8001
CAMERA_OPEN=false
DISPLAY_ACTIVE=false
YOLO_ACTIVE=false
YOLO_CLASSES=person
YOLO_MODEL=/full/path/to/src/models/yolov8n.pt
SWAP_ACTIVE=false
SWAP_TARGET=person
SWAP_CAMERA=1
```

- `YOLO_CLASSES`: comma-separated classes to draw, e.g. `person,dog`.
- `YOLO_MODEL`: path to the YOLO weights. Defaults to the bundled `src/models/yolov8n.pt`.
- `SWAP_TARGET`: the class the swapper watches for. Must match a YOLO class name exactly.
- `SWAP_CAMERA`: the camera index to switch to.

Edit with `cswap-hub config`

## Camera Swapper

`cswap-swap on` opens the display and YOLO detection if they're off, then checks each frame for `SWAP_TARGET`. If the target is missing for 30 frames in a row, it switches to `SWAP_CAMERA`, turns YOLO off, and turns the swapper off. Run `cswap-swap on` again to watch for the target after a swap. There is no automatic switch back yet.

## Design Pattern

Commands map to functions via a control dictionary:

```python
CHURCHSWAP_CONTROLS = {
    "on": [open_cv, "open_cv"],
    "off": [close_cv, "close_cv"],
    "detect": [start_display, "start_display"],
    "nodetect": [stop_display, "stop_display"],
    "detect_on": [start_detect, "start_detect"],
    "detect_off": [stop_detect, "stop_detect"],
    "swap_on": [start_swap, "start_swap"],
    "swap_off": [stop_swap, "stop_swap"],
}
```

The server receives a command string, looks it up in the dict, and executes the corresponding function.
