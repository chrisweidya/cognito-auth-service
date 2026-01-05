#!/bin/sh

echo $BACKEND_URL
if [[ -z "${BACKEND_URL}" ]]; then
    echo "BACKEND_URL is not set. Please set it before running this script."
    exit 1
fi

export DOLLAR="$"
envsubst < nginx.template.conf > /etc/nginx/nginx.conf
nginx -g "daemon off;"