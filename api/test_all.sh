export $(cat ../env/.env.local | xargs)
poetry run pytest --cov-report term-missing --cov=project/ --durations=10 tests/unit_tests/