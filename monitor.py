import requests
import time

CHANNEL_ID = "07bf31378761ba437c7d382822b05b10"

WEBHOOK_URL = "https://discord.com/api/webhooks/1471495816630763664/SwLaB8YJeTMoC8Ml-P4kwcH9KXZxQoc7tNtOZHpPuvGS-Gkow9aHeT5DNnAr4rYAYpqx"

CHECK_INTERVAL = 5  # 5초 체크

def is_live():
    url = f"https://api.chzzk.naver.com/service/v1/channels/{CHANNEL_ID}"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)
    data = response.json()

    return data["content"]["openLive"]

def send_discord():
    data = {
        "content": f"🚨 사탕짱 방송 시작!\nhttps://chzzk.naver.com/{CHANNEL_ID}"
    }
    requests.post(WEBHOOK_URL, json=data)

print("🔍 사탕짱 방송 대기 중...")

was_live = False

while True:
    try:
        live = is_live()

        if live and not was_live:
            print("🚨 방송 시작 감지!")
            send_discord()

        was_live = live
        time.sleep(CHECK_INTERVAL)

    except Exception as e:
        print("에러:", e)
        time.sleep(5)
