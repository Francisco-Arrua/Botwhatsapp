import time
from datetime import datetime, timedelta

from messages import WEEK_SCHEDULE
from config import CHECK_INTERVAL
from twilio_client import send_whatsapp


# evita reenvíos
sent_activities = set()
sent_feedbacks = set()


def run_scheduler():
    print("⏰ Scheduler iniciado")

    while True:
        now = datetime.now()
        today = now.strftime("%A").lower()
        current_time = now.strftime("%H:%M")

        if today in WEEK_SCHEDULE:
            for activity in WEEK_SCHEDULE[today]:
                activity_time = activity["time"]
                activity_id = f"{today}-{activity_time}-{activity['text']}"

                # 1️⃣ Enviar actividad
                if activity_time == current_time and activity_id not in sent_activities:
                    message = activity["text"]

                    if activity.get("track"):
                        message += "\n\nRespondé OK cuando empieces"

                    send_whatsapp(message)
                    sent_activities.add(activity_id)
                    print(f"📤 Actividad enviada: {activity['text']}")

                # 2️⃣ Enviar feedback (si corresponde)
                if activity.get("track") and "feedback_after" in activity:
                    feedback_time = (
                        datetime.strptime(activity["time"], "%H:%M")
                        + timedelta(minutes=activity["feedback_after"])
                    ).strftime("%H:%M")

                    feedback_id = f"{activity_id}-feedback"

                    if feedback_time == current_time and feedback_id not in sent_feedbacks:
                        send_whatsapp(
                            f"📊 ¿Cómo te fue con *{activity['text']}*?\n"
                            "Respondé: mal / normal / bien / muy bien / excelente"
                        )
                        sent_feedbacks.add(feedback_id)
                        print(f"📊 Feedback enviado: {activity['text']}")

        time.sleep(CHECK_INTERVAL)
