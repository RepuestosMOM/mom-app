import base64
import json
import os
from httplib2 import Http

def send_billing_notification_mom(event, context):
    """
    Cloud Function que se activa por un mensaje de Pub/Sub desde Cloud Billing
    para el proyecto 'odoo-424304'.
    Extrae los datos de facturación y los envía a un chat de Google Workspace.
    """
    print("Función 'billing-notifier-mom' iniciada. Procesando evento...")

    # La URL del webhook se obtiene de una variable de entorno.
    webhook_url = os.environ.get('CHAT_WEBHOOK_URL_MOM')
    if not webhook_url:
        print("Error: La variable de entorno CHAT_WEBHOOK_URL_MOM no está configurada.")
        return

    # Los datos de facturación vienen codificados en base64.
    pubsub_data = base64.b64decode(event['data']).decode('utf-8')
    billing_data = json.loads(pubsub_data)

    cost_amount = billing_data.get('costAmount', 0)
    budget_amount = billing_data.get('budgetAmount', 0)
    currency = billing_data.get('currencyCode', 'USD')
    project_id = context.resource.get('name', '').split('/')[-1]

    # Formatear el mensaje para Google Chat.
    message_body = {
        "cardsV2": [{
            "cardId": "billing-alert-mom",
            "card": {
                "header": {
                    "title": f"Alerta de Facturación: {project_id}",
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
        headers={'Content-Type': 'application/json; charset=UTF-8'},
        body=json.dumps(message_body),
    )

    if response[0].status == 200:
        print("Notificación enviada con éxito a cio@repuestosmom.cl.")
    else:
        print(f"Error al enviar la notificación. Código de estado: {response[0].status}")
        print(response)

    print("Función finalizada.")