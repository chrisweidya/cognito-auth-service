source ../env/.env.local

docker stop auth-nginx
docker rm auth-nginx
docker run -d -p 80:80 \
-e BACKEND_URL=$BACKEND_URL \
--log-opt max-size=10m --log-opt max-file=5 --name auth-nginx auth-nginx