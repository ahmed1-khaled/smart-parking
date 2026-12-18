# ==================================
import os as _os
_BASE_DIR = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
MODEL_PATH = _os.path.join(_BASE_DIR, "Models", "V6 best.pt")
VIDEO_SOURCE = _os.path.join(_BASE_DIR, "Input Videos", "Test 4.mp4")

CONF_THRESHOLD = 0.5
COST_PER_INTERVAL = 1
INTERVAL_SECONDS = 5

EMPTY_CONFIRM_FRAMES = 10
OCCUPIED_CONFIRM_FRAMES = 5


EMPTY_CLASS_NAME = "free"
OCCUPIED_CLASS_NAME = "car"
# ==================================
