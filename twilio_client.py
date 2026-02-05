import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

# Debug: verificar credenciales
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
whatsapp_from = os.getenv("TWILIO_WHATSAPP_FROM")
whatsapp_to = os.getenv("TWILIO_WHATSAPP_TO")

print(f"🔐 Credenciales cargadas:")
print(f"  - Account SID: {account_sid[:10]}..." if account_sid else "  - Account SID: ❌ NO CARGADO")
print(f"  - From: {whatsapp_from}")
print(f"  - To: {whatsapp_to}")

client = Client(account_sid, auth_token)

def send_whatsapp(message: str):
    try:
        print(f"📤 Intentando enviar: {message}")
        response = client.messages.create(
            body=message,
            from_=whatsapp_from,
            to=whatsapp_to
        )
        print(f"✅ Mensaje enviado exitosamente - SID: {response.sid}")
        return response
    except Exception as e:
        print(f"❌ Error al enviar mensaje: {type(e).__name__}: {e}")
        return None
