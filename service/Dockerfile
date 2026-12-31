# Service image, built and tested in CI, ready if the host changes.
FROM ghcr.io/astral-sh/uv:0.14.0 AS uv

FROM python:3.15-slim AS builder
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /service
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --python /usr/local/bin/python3

FROM python:3.15-slim
RUN useradd --system --no-create-home service
WORKDIR /service
COPY --from=builder /service/.venv .venv
COPY . .
USER service
ENV PATH="/service/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
