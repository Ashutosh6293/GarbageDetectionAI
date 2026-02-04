# import os
# import cv2
# import time
# import json
# from datetime import datetime

# from detector import detect_garbage
# from whatsapp import send_alert
# from config import CAMERAS, SCAN_INTERVAL, ALERT_COOLDOWN

# # RTSP timeout + transport fix
# os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;tcp|stimeout;5000000"

# LAST_ALERT_FILE = "last_alert.json"

# # Load last alert timestamps
# if os.path.exists(LAST_ALERT_FILE):
#     with open(LAST_ALERT_FILE) as f:
#         last_alert = json.load(f)
# else:
#     last_alert = {}

# while True:
#     print(f"\nScan started at {datetime.now()}")

#     for camera_name, rtsp in CAMERAS.items():
#         print(f"Connecting camera: {camera_name}")

#         cap = cv2.VideoCapture(rtsp, cv2.CAP_FFMPEG)
#         cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

#         if not cap.isOpened():
#             print(f"Camera not opened: {camera_name}")
#             continue

#         ret, frame = cap.read()
#         cap.release()

#         if not ret or frame is None:
#             print(f"No frame from camera: {camera_name}")
#             continue

#         print(f"Frame OK from {camera_name}")

#         detected, img_path = detect_garbage(frame, camera_name)
#         print(f"Garbage detected: {detected}")

#         now = time.time()
#         last_time = last_alert.get(camera_name, 0)

#         if detected and img_path and (now - last_time > ALERT_COOLDOWN):
#             image_name = os.path.basename(img_path)
#             image_url = f"https://5d979975516a.ngrok-free.app/images/{image_name}"

#             print(f"Image URL: {image_url}")

#             # ✅ FIXED LINE
#             send_alert(image_url, camera_name)

#             last_alert[camera_name] = now
#             with open(LAST_ALERT_FILE, "w") as f:
#                 json.dump(last_alert, f)

#             print(f"WhatsApp alert sent: {camera_name}")
#         else:
#             print(f"No alert / cooldown active: {camera_name}")

#     print("Waiting for next scan...\n")
#     time.sleep(SCAN_INTERVAL)






import os
import cv2
import time
import json
from datetime import datetime

from detector import detect_garbage
from telegram_alert import send_alert   # ✅ UPDATED
from config import CAMERAS, SCAN_INTERVAL, ALERT_COOLDOWN

# RTSP timeout + transport fix
os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;tcp|stimeout;5000000"

LAST_ALERT_FILE = "last_alert.json"

# Load last alert timestamps
if os.path.exists(LAST_ALERT_FILE):
    with open(LAST_ALERT_FILE) as f:
        last_alert = json.load(f)
else:
    last_alert = {}

while True:
    print(f"\nScan started at {datetime.now()}")

    for camera_name, rtsp in CAMERAS.items():
        print(f"Connecting camera: {camera_name}")

        cap = cv2.VideoCapture(rtsp, cv2.CAP_FFMPEG)
        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        if not cap.isOpened():
            print(f"❌ Camera not opened: {camera_name}")
            continue

        ret, frame = cap.read()
        cap.release()

        if not ret or frame is None:
            print(f"❌ No frame from camera: {camera_name}")
            continue

        print(f"✅ Frame OK from {camera_name}")

        detected, img_path = detect_garbage(frame, camera_name)
        print(f"Garbage detected: {detected}")

        now = time.time()
        last_time = last_alert.get(camera_name, 0)

        if detected and img_path and (now - last_time > ALERT_COOLDOWN):
            image_name = os.path.basename(img_path)
            # image_url = f"https://a408b92ed600.ngrok-free.app/images/{image_name}"

            # print(f"📸 Image URL: {image_url}")

            # ✅ TELEGRAM ALERT
            send_alert(img_path, camera_name)

            last_alert[camera_name] = now
            with open(LAST_ALERT_FILE, "w") as f:
                json.dump(last_alert, f)

            print(f"✅ Telegram alert sent: {camera_name}")
        else:
            print(f"⏳ No alert / cooldown active: {camera_name}")

    print("Waiting for next scan...\n")
    time.sleep(SCAN_INTERVAL)
