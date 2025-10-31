# --- Etapa 1: Build ---
FROM node:18-alpine as builder

WORKDIR /app

COPY package.json ./
COPY package-lock.json ./
RUN npm install

COPY . .

RUN npm run build

# --- Etapa 2: Serve ---
FROM nginx:1.23-alpine

# Instala gettext para tener `envsubst`
RUN apk add --no-cache gettext

# Copia los archivos estáticos
COPY --from=builder /app/build /usr/share/nginx/html

# Copia la plantilla de configuración de Nginx y el script de inicio
COPY nginx.conf.template /etc/nginx/conf.d/default.conf.template
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Expone el puerto por defecto, Cloud Run lo mapeará
EXPOSE 8080

ENTRYPOINT ["/entrypoint.sh"]
