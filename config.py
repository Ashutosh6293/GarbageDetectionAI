from dotenv import load_dotenv
import os

load_dotenv()
# ===== RTSP Cameras =====
BASE_RTSP = os.getenv("BASE_RTSP")



# 🔧 TEST MODE (first run only 1–3)
CAMERAS = {
    f"Pillar-{ch}": f"{BASE_RTSP}?channel={ch}&subtype=1"
    for ch in range(1, 65)   # change to 65 after testing
}


# ===== YOLO =====
MODEL_PATH = "model/best.pt"
CONFIDENCE = 0.15

# ===== Scan Settings =====
SCAN_INTERVAL = 1800  # 30 minutes (seconds)
ALERT_COOLDOWN = 3600  # 30 min per camera

# ===== Paths =====
IMAGE_DIR = "detected_images"











