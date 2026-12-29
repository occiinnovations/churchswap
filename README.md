# ChurchSwap

Churchswap is a FastAPI system for camera control via OpenCV and YOLO. Combining with [Nodary](https://github.com/occiinnovations/nodary).

Using YOLOv8 computer vision, it monitors a podium area via an input source such as OBS or an ATEM. When someone is at the podium, the system keeps the focused camera view active. When the podium zone is empty, it automatically switches to an alternative source or a sub-source.

I'd define a sub-source as switching sources within OBS instead of switching from OBS to ATEM, for example.

This enables seamless, hands-free camera management for livestreaming without requiring a dedicated operator to manually switch between views.

## Commands

- `on` — open camera
- `off` — close camera
- `detect` — start display
- `nodetect` — stop display

## Setup

```bash
pip install -r requirements.txt
```

## CLI

```bash
python -m src.cli on       # start server
python -m src.cli off      # stop server
python -m src.cli config   # edit config
```

## Direct

```bash
python -m src.main         # start server directly
python test.py             # test client
```

Config: `~/.churchswap/.env`
