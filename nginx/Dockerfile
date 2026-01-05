# nonroot user
FROM nginxinc/nginx-unprivileged:1.29.0-alpine

WORKDIR /nginx
COPY nginx.template.conf ./
COPY /scripts/docker_run.sh ./

CMD ["./docker_run.sh"]