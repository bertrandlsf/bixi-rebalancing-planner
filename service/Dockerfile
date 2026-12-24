# Image du service, construite et testée en CI, prête si l'hébergeur change.
FROM ghcr.io/astral-sh/uv:0.14.0 AS uv

FROM python:3.12-slim AS builder
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /service
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --python /usr/local/bin/python3

FROM python:3.12-slim
RUN useradd --system --no-create-home service
WORKDIR /service
COPY --from=builder /service/.venv .venv
COPY . .
USER service
ENV PATH="/service/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
