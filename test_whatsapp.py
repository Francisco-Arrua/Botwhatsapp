from twilio_client import send_whatsapp
import time

print("\n🧪 TEST DE ENVÍO DE MENSAJE WHATSAPP\n")
print("Intentando enviar mensaje de prueba...\n")

result = send_whatsapp("🧪 Mensaje de PRUEBA desde el bot")

time.sleep(2)

if result:
    print("\n✅ El mensaje se envió correctamente")
    print(f"ID del mensaje: {result.sid}")
else:
    print("\n❌ Error al enviar el mensaje - revisa los errores arriba")
