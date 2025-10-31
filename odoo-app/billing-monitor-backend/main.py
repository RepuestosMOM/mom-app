from fastapi import FastAPI, HTTPException
import uvicorn
from google.cloud import monitoring_v3
from google.api_core import exceptions
from datetime import datetime, timedelta
# --- Importación para Autenticación Explícita ---
from google.auth import default
from google.auth.transport.requests import Request

# --- Configuración ---
PROJECT_ID = "odoo-424304"
FUNCTION_NAMES = [
    "billing-notifier-mom",
    "billing-notifier-function",
    "billing-health-check"
]

# --- Clientes de Google Cloud ---
# Se instancian fuera de los endpoints para reutilizar la conexión.
try:
    # --- Autenticación Explícita para Desarrollo Local ---
    # Esto fuerza al cliente a usar las credenciales de 'gcloud auth login'.
    # En GKE, con Workload Identity, estas líneas no son necesarias,
    # pero no perjudican.
    credentials, project_id = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    monitoring_client = monitoring_v3.MetricServiceClient(credentials=credentials)
except Exception as e:
    print(f"Error al inicializar el cliente de Google Cloud Monitoring: {e}")
    monitoring_client = None

# --- Creación de la Aplicación ---
app = FastAPI()


# --- Endpoints de la API ---

@app.get("/api/health")
def check_health():
    """
    Endpoint de chequeo de salud.
    Confirma que el servicio está vivo y respondiendo.
    """
    return {"status": "ok", "message": "Billing Monitor Backend is running!"}


@app.get("/api/functions/status")
def get_functions_status():
    """
    Obtiene el estado y el número de ejecuciones de las Cloud Functions
    monitorizadas en las últimas 24 horas.
    """
    if not monitoring_client:
        raise HTTPException(
            status_code=500,
            detail="El cliente de Google Cloud Monitoring no está inicializado."
        )

    # Definir el intervalo de tiempo para la consulta (últimas 24 horas)
    now = datetime.utcnow()
    start_time = now - timedelta(hours=24)
    interval = monitoring_v3.TimeInterval(
        {
            "start_time": {"seconds": int(start_time.timestamp())},
            "end_time": {"seconds": int(now.timestamp())},
        }
    )

    results = []
    for function_name in FUNCTION_NAMES:
        try:
            # Construir el filtro para la métrica de ejecuciones
            filter_str = (
                f'metric.type = "cloudfunctions.googleapis.com/function/execution_count" '
                f'AND resource.labels.function_name = "{function_name}"'
            )

            # Realizar la petición a la API de Cloud Monitoring
            time_series = monitoring_client.list_time_series(
                request={
                    "name": f"projects/{PROJECT_ID}",
                    "filter": filter_str,
                    "interval": interval,
                    "view": monitoring_v3.ListTimeSeriesRequest.TimeSeriesView.FULL,
                }
            )

            # Procesar los resultados
            total_executions = 0
            series_list = list(time_series)
            if series_list:
                for point in series_list[0].points:
                    total_executions += point.value.int64_value

            results.append({
                "function_name": function_name,
                "status": "ok",
                "total_executions_last_24h": total_executions
            })

        except exceptions.GoogleAPICallError as e:
            results.append({
                "function_name": function_name,
                "status": "error",
                "error_message": f"Error de API al consultar la función: {e}"
            })
        except Exception as e:
            results.append({
                "function_name": function_name,
                "status": "error",
                "error_message": f"Error inesperado: {e}"
            })

    return {"data": results}


# --- Punto de Entrada para Ejecución Local ---
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
