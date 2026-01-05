# Cognito Access Token Validation Middleware

Requests going to this service will be checked against cognito. More specifically, the `access_token` cookie will be validated before requests are allowed to pass through. Otherwise, a 401 (invalid credentials) is issued.

## Nginx

1. Routes subrequest to internal auth api to verify `access_token` cognito cookie (set by webapp).
2. If 200 response received, pass the request to backend.

## Auth API (Fast API)

2. Checks whether cookie is valid, returns 401 if it's invalid/missing or 200 if it's ok.

## Local Deployment

1. Create a `/env/.env.local` file and populate with the following:

```
BACKEND_URL=<backend_url>
AUTH_PORT=8000
AUTH_HOST=api
CLIENT_IDS=<user_pool_client1>,<user_pool_client2>
USER_POOL_ID=ap-southeast-1_xxxx
```

2. `docker-compose -f docker-compose-local.yml build`
3. `docker-compose -f docker-compose-local.yml up`

## ECS Deployment

1.
