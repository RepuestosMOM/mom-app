# --- Etapa 1: Builder ---
# Esta etapa instala las dependencias en un entorno virtual.
FROM python:3.11-slim as builder

# Evita que Python escriba archivos .pyc
ENV PYTHONDONTWRITEBYTECODE 1
# Asegura que la salida de Python no se almacene en búfer
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Instala dependencias
COPY requirements.txt .
RUN python -m venv /opt/venv
# Activa el venv y actualiza pip antes de instalar
RUN . /opt/venv/bin/activate && \
    pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# --- Etapa 2: Runner ---
# Esta es la imagen final, más ligera y segura.
FROM python:3.11-slim

# Crea un usuario no-root para ejecutar la aplicación
RUN groupadd -r appgroup && useradd --no-log-init -r -g appgroup appuser
USER appuser

WORKDIR /home/appuser/app

# Copia el entorno virtual con las dependencias desde la etapa 'builder'
COPY --from=builder /opt/venv /opt/venv

# Copia el código de la aplicación
COPY . .

# Expone el puerto en el que correrá la aplicación
EXPOSE 8080

# Activa el entorno virtual y ejecuta la aplicación con Uvicorn
# El CMD está en formato JSON para ser un 'exec form', que es más robusto.
CMD ["/opt/venv/bin/uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
