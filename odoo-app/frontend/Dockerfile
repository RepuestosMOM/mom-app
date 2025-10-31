# --- Etapa 1: Build ---
# Usa una imagen de Node para construir la aplicación React.
FROM node:18-alpine as builder

WORKDIR /app

# Copia package.json y package-lock.json para instalar dependencias.
# Se copian por separado para aprovechar el cache de Docker.
COPY package.json ./
COPY package-lock.json ./
RUN npm install

# Copia el resto del código fuente.
COPY . .

# Construye la aplicación para producción.
RUN npm run build

# --- Etapa 2: Serve ---
# Usa una imagen de Nginx muy ligera para servir los archivos estáticos.
FROM nginx:1.23-alpine

# Copia los archivos estáticos construidos desde la etapa 'builder'.
# La carpeta 'build' es donde react-scripts coloca el resultado.
COPY --from=builder /app/build /usr/share/nginx/html

# (Opcional pero recomendado) Copia una configuración personalizada de Nginx
# para que funcione bien con aplicaciones de una sola página (SPA) como React.
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Expone el puerto 80, el puerto por defecto de Nginx.
EXPOSE 80

# El comando por defecto de la imagen de Nginx ya es iniciar el servidor,
# así que no necesitamos un CMD.
