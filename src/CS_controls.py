from .CS_functions import open_cv, close_cv, stop_display, start_display

CHURCHSWAP_CONTROLS = {
    "on": [open_cv, "open_cv"],
    "off": [close_cv, "close_cv"],
    "detect": [start_display, "start_display"],
    "nodetect": [stop_display, "stop_display"],
}
