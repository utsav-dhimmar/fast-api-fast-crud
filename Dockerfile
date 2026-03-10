# BASE IMAGE
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS builder

# working dir
WORKDIR /app

# DO NOT INSTALL dev depedncies 
ENV UV_NO_DEV=1

COPY uv.lock pyproject.toml ./


RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project --no-dev


COPY . .


RUN uv sync --locked --no-dev


FROM python:3.13-slim-bookworm


WORKDIR /app


COPY --from=builder /app/.venv /app/.venv
COPY --from=builder /app /app/


ENV PATH="/app/.venv/bin:$PATH"


EXPOSE 8000


CMD [ "/app/.venv/bin/fastapi","run","./app/main.py" ]