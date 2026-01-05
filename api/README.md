# Flow of the auth-service:

1. Receive request from Nginx Reverse Proxy with the `access_token` cookie set by Cognito
2. Verify the cookie:

- Verify the structure of the token
- Send to Cognito endpoint to verify against the User Pool (valid token)

3. If the cookie is valid, return `200`, else return `403`

## Development

1. Install the `Flake8` extension in VSCode: [Flake8](https://marketplace.visualstudio.com/items?itemName=ms-python.flake8) and `Black` code formatter: [Black](https://marketplace.visualstudio.com/items?itemName=ms-python.black-formatter)

- `Ctrl + Shift + P` and open up `User Settings (JSON)` to add the following configuration to Flake8:

```
"[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter",
    "editor.formatOnSave": true
  },
"flake8.args": ["--select=E20,E21,E22,E23,E24,E3,F401,F8", "--ignore=E226"]
```

2. Setup `Poetry` dependency manager

- Note: this might not work on MacOS. If it fails, use `brew install poetry` instead.

```
curl -sSL https://install.python-poetry.org | python3 -
```

3. Use `Poetry` to setup the environment and run the web server

```
poetry install // install dependencies
poetry shell // activate virtual environment
```

4. Setup `pre-commit`

```shell
pre-commit install && pre-commit autoupdate
```

5. Run the FastAPI app in development mode using `run_api_local.sh`

- This script automatically loads the environment variables from `/env/.env.local` and starts the FastAPI instance in dev mode

```
./run_api_local.sh
```

### Note:

- A pre-commit hook will run to ensure linting before each push
- Run `test-all.sh` to run all unit tests

## Endpoints

### `GET /health`

- Health check on whether the auth server is running
- **Returns:** `200` if online

### `GET /verify`

- Verify the Cookie
- **Returns:** `200` if valid, else `403`

## Deploying/Hosting

```bash
poetry install
poetry shell
fastapi run main.py // Either this
python main.py // Or this
```
