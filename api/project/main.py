import os

import uvicorn
from fastapi import FastAPI, Request, Response
from src.utils.logging import logger  # relative path
from src.verification.verify_base import verify_token  # relative path

app = FastAPI()


@app.get("/health")
def health_check(response: Response):
    response.status_code = 200
    return {"status": "healthy!"}


@app.post("/verify")
def verify(request: Request, response: Response):
    access_token = request.cookies.get("access_token")
    request_method = request.headers.get("x-original-method")
    if verify_token(access_token, request_method):
        response.status_code = 200
    else:
        response.status_code = 401
    return


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("AUTH_PORT", 8000)),
        reload=True,
    )
    logger.info(f"Started on {os.getenv('AUTH_HOST')}:{os.getenv('AUTH_PORT')}")
