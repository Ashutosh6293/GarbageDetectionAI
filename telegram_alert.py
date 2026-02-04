

import requests
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_ID = os.getenv("GROUP_ID")



def send_alert(image_path, camera_name):

    if not os.path.exists(image_path):
        print("❌ Image file not found:", image_path)
        return

    caption = (
        "🚨 *Garbage Detected!*\n"
        f"📍 Camera: {camera_name}\n"
        "🧹 Immediate cleaning required"
    )

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"

    with open(image_path, "rb") as photo:
        response = requests.post(
            url,
            data={
                "chat_id": GROUP_ID,
                "caption": caption,
                "parse_mode": "Markdown"
            },
            files={
                "photo": photo
            }
        )

    if response.status_code == 200:
        print("✅ Telegram IMAGE + MESSAGE sent")
    else:
        print("❌ Telegram FAILED")
        print(response.text)






