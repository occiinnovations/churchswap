# ChurchSwap

FastAPI service for controlling camera capture and display. Designed as an independent module that integrates with [Nodary](https://github.com/occiinnovations/nodary).

## How It Works

ChurchSwap runs a FastAPI server that accepts commands and manages camera state. Commands come via CLI or HTTP. The server tracks camera and display state in `~/.churchswap/.env`.

## File Structure

```txt
src/churchswap/
├── main.py              # FastAPI server + endpoints
├── cli.py               # CLI entry points (hub, cam, window)
├── CS_controls.py       # Command dict mapping
├── CS_functions.py      # Camera/display logic
├── config.py            # Config management
└── __init__.py
```

## Install

```bash
pip install -e .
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
cswap-cam off           # close camera
cswap-hub off           # stop server
```

Edit config:

```bash
cswap-hub config
```

## HTTP

```python
POST /command/on         # open camera
POST /command/off        # close camera
POST /command/detect     # show display
POST /command/nodetect   # hide display
POST /off                # shutdown
```

## Configuration

Config file: `~/.churchswap/.env`

```env
API_HOST=0.0.0.0
API_PORT=8001
CAMERA_OPEN=false
DISPLAY_ACTIVE=false
```

Edit with `cswap-hub config`

## Design Pattern

Commands map to functions via a control dictionary:

```python
CHURCHSWAP_CONTROLS = {
    "on": [open_cv, "open_cv"],
    "off": [close_cv, "close_cv"],
    "detect": [start_display, "start_display"],
    "nodetect": [stop_display, "stop_display"],
}
```

The server receives a command string, looks it up in the dict, and executes the corresponding function.
