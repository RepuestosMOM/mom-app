# --- Etapa 1: Base ---
# Usamos una imagen oficial de Python. 'slim' es una versión ligera,
# lo que resulta en una imagen final más pequeña y segura.
FROM python:3.11-slim

# --- Etapa 2: Configuración del Entorno ---
# Establecemos un directorio de trabajo dentro del contenedor.
# Todos los comandos siguientes se ejecutarán en este directorio.
WORKDIR /app

# --- Etapa 3: Instalación de Dependencias ---
# Copiamos solo el archivo de requerimientos primero. Docker cachea las capas,
# así que si no cambiamos este archivo, no volverá a instalar todo,
# haciendo las construcciones futuras mucho más rápidas.
COPY requirements.txt .

# Instalamos las dependencias de Python.
# '--no-cache-dir' reduce el tamaño de la imagen.
RUN pip install --no-cache-dir -r requirements.txt

# --- Etapa 4: Copia del Código de la Aplicación ---
# Copiamos el resto del código de nuestra aplicación al contenedor.
COPY . .

# --- Etapa 5: Exposición del Puerto ---
# Le informamos a Docker que el contenedor escuchará en el puerto 8080.
# Este es el puerto que Uvicorn está configurado para usar.
EXPOSE 8080

# --- Etapa 6: Comando de Ejecución ---
# Este es el comando que se ejecutará cuando el contenedor se inicie.
# Le dice a Uvicorn que inicie nuestra aplicación 'app' desde el archivo 'main.py'.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
