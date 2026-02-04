from ultralytics import YOLO
import cv2
import os
from datetime import datetime
from config import MODEL_PATH, CONFIDENCE, IMAGE_DIR

model = YOLO(MODEL_PATH)
os.makedirs(IMAGE_DIR, exist_ok=True)

def detect_garbage(frame, camera_name):
    results = model(frame, verbose=False)

    for r in results:
        for box in r.boxes:
            if box.conf.item() >= CONFIDENCE:
                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{camera_name}_{ts}.jpg"
                path = os.path.join(IMAGE_DIR, filename)

                cv2.imwrite(path, frame)
                return True, path

    return False, None




