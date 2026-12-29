from .CS_functions import open_cv, close_cv, stop_display, start_display, start_detect, stop_detect

CHURCHSWAP_CONTROLS = {
    "on": [open_cv, "open_cv"],
    "off": [close_cv, "close_cv"],
    "detect": [start_display, "start_display"],
    "nodetect": [stop_display, "stop_display"],
    "detect_on": [start_detect, "start_detect"],
    "detect_off": [stop_detect, "stop_detect"],
}
