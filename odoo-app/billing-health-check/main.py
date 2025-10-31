import os
import json
from httplib2 import Http

def send_health_check(event, context):
    """
    Cloud Function que envía un mensaje de 'health check' a Google Chat.
    Se activa por un mensaje de Pub/Sub, idealmente desde Cloud Scheduler.
    """
    print("Función de Health Check iniciada.")

    webhook_url = os.environ.get('CHAT_WEBHOOK_URL')
    if not webhook_url:
        print("Error: La variable de entorno CHAT_WEBHOOK_URL no está configurada.")
        return

    message_body = {
        "text": "Health Check: El sistema de monitoreo de facturación está activo."
    }

    http_obj = Http()
    response = http_obj.request(
        uri=webhook_url,
        method='POST',
        headers={'Content-Type': 'application/json; charset=UTF-8'},
        body=json.dumps(message_body),
    )

    if response[0].status == 200:
        print("Mensaje de Health Check enviado con éxito.")
    else:
        print(f"Error al enviar el Health Check. Código de estado: {response[0].status}")
        print(response)

    print("Función de Health Check finalizada.")
