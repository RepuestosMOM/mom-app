import base64
import json
import os
from httplib2 import Http

def send_billing_notification(event, context):
    """
    Cloud Function que se activa por un mensaje de Pub/Sub desde Cloud Billing.
    Extrae los datos de facturación y los envía a un chat de Google Workspace.
    """
    print("Función iniciada. Procesando evento...")

    # La URL del webhook se obtiene de una variable de entorno para mayor seguridad.
    webhook_url = os.environ.get('CHAT_WEBHOOK_URL')
    if not webhook_url:
        print("Error: La variable de entorno CHAT_WEBHOOK_URL no está configurada.")
        return

    # Los datos de facturación vienen codificados en base64.
    pubsub_data = base64.b64decode(event['data']).decode('utf-8')
    billing_data = json.loads(pubsub_data)

    cost_amount = billing_data.get('costAmount', 0)
    budget_amount = billing_data.get('budgetAmount', 0)
    currency = billing_data.get('currencyCode', 'USD')

    # Formatear el mensaje para Google Chat (usando formato de tarjetas).
    message_body = {
        "cardsV2": [{
            "cardId": "billing-alert",
            "card": {
                "header": {
                    "title": "Alerta de Facturación de GCP",
                    "subtitle": f"Presupuesto: {budget_amount:.2f} {currency}",
                    "imageUrl": "https://cloud.google.com/images/social-icon-google-cloud-1200-630.png",
                    "imageType": "CIRCLE"
                },
                "sections": [{
                    "header": "Resumen del Costo Actual",
                    "widgets": [{
                        "decoratedText": {
                            "topLabel": "Costo Acumulado",
                            "text": f"<b><font color='#d93025'>{cost_amount:.2f} {currency}</font></b>",
                            "startIcon": {
                                "knownIcon": "DOLLAR"
                            }
                        }
                    }]
                }]
            }
        }]
    }

    # Enviar el mensaje al webhook de Google Chat.
    http_obj = Http()
    response = http_obj.request(
        uri=webhook_url,
        method='POST',
        headers={'Content-Type': 'application/json; charset=UTF--8'},
        body=json.dumps(message_body),
    )

    if response[0].status == 200:
        print("Notificación enviada con éxito.")
    else:
        print(f"Error al enviar la notificación. Código de estado: {response[0].status}")
        print(response)

    print("Función finalizada.")