import time
from datetime import datetime
from messages import WEEK_SCHEDULE
from config import CHECK_INTERVAL
from twilio_client import send_whatsapp

sent_today = set()

def run_scheduler():
    print("⏰ Scheduler iniciado")

    while True:
        now = datetime.now()
        today = now.strftime("%A").lower()
        current_time = now.strftime("%H:%M")

        if today in WEEK_SCHEDULE:
            for task in WEEK_SCHEDULE[today]:
                task_time = task["time"]
                task_text = task["text"]
                track = task.get("track", False)
                feedback_after = task.get("feedback_after")

                key = f"{today}-{task_time}-{task_text}"

                if current_time == task_time and key not in sent_today:
                    send_whatsapp(task_text)  # 🔥 ESTE es el cambio importante
                    print(f"📤 Enviado: {task_text}")

                    if track:
                        print(f"📊 Tracking activo (feedback en {feedback_after} min)")

                    sent_today.add(key)

        # reset diario
        if current_time == "00:00":
            sent_today.clear()

        time.sleep(CHECK_INTERVAL)
