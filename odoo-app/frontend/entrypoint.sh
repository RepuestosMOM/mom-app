#!/bin/sh
set -e

# Reemplaza las variables en la plantilla y crea el archivo de configuración final
envsubst '${PORT} ${BACKEND_URL}' < /etc/nginx/conf.d/default.conf.template > /etc/nginx/conf.d/default.conf

# Inicia Nginx en primer plano
nginx -g 'daemon off;'
