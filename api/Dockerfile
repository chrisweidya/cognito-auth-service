FROM python:3.12-alpine AS build

ENV POETRY_VIRTUALENVS_IN_PROJECT=1 \
    POETRY_NO_INTERACTION=1 \
    POETRY_HOME="/opt/poetry"

ENV PATH="$POETRY_HOME/bin:$PATH"

COPY poetry.lock pyproject.toml ./

# extract requirements.txt
RUN apk update \
    && apk add --no-cache curl \
    && curl -sSL https://install.python-poetry.org | POETRY_VERSION=1.8.3 python3 - \
    && poetry self add poetry-plugin-export=1.8.0 \
    && poetry export -f requirements.txt -o requirements.txt --without dev


FROM python:3.12-alpine

# python dependencies
WORKDIR /app
COPY --from=build requirements.txt requirements.txt
RUN apk update && apk upgrade \
    && pip3 install --no-cache-dir --upgrade pip~=25.0.0 \
    && pip3 install --no-cache-dir -r requirements.txt \
    && rm -rf /var/cache/apk/*

COPY ./project /app

# nonroot user
ENV UID=10000
RUN addgroup --gid $UID nonroot && \
    adduser -D -H -u $UID -G nonroot nonroot
USER nonroot

EXPOSE 8000

CMD ["python", "main.py"]
