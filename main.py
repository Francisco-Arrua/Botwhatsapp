from datetime import datetime
from twilio_client import send_whatsapp
from scheduler import run_scheduler

now = datetime.now().strftime("%H:%M")

send_whatsapp(f"🟢 Bot iniciado correctamente ({now})")


run_scheduler()