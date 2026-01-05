export $(cat ../env/.env.local | xargs)
poetry run fastapi dev project/main.py