import os
import uvicorn
from fastapi import FastAPI
from typing import List, Dict, Any

app = FastAPI(
    title="Backend Service",
    description="API para el servicio de backend en Cloud Run.",
    version="0.1.0"
)

@app.get("/")
def read_root():
    """Endpoint de bienvenida."""
    return {"message": "Hola Mundo desde el backend de FastAPI"}

@app.get("/health")
def health_check():
    """Endpoint de health check para Kubernetes."""
    return {"status": "ok"}

@app.get("/api/monitored-projects", response_model=List[Dict[str, Any]])
def get_monitored_projects():
    """
    Endpoint que devuelve datos de facturación de los proyectos monitorizados.
    NOTA: Por ahora, estos datos son simulados (mock).
    """
    mock_data = [
        {
            "projectId": "odoo-424304",
            "projectName": "Proyecto Odoo Principal",
            "cost": 125.50,
            "budget": 200.00,
            "currency": "USD"
        },
        {
            "projectId": "frontend-webapp-31245",
            "projectName": "Aplicación Web Frontend",
            "cost": 78.20,
            "budget": 150.00,
            "currency": "USD"
        },
        {
            "projectId": "data-analytics-pipeline",
            "projectName": "Pipeline de Datos",
            "cost": 215.80,
            "budget": 300.00,
            "currency": "USD"
        }
    ]
    return mock_data

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
