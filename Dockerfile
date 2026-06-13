FROM python:3.12-slim

ARG HURL_VERSION=8.0.0

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl ca-certificates \
    && curl --location --remote-name \
        "https://github.com/Orange-OpenSource/hurl/releases/download/${HURL_VERSION}/hurl_${HURL_VERSION}_amd64.deb" \
    && apt-get install -y --no-install-recommends "./hurl_${HURL_VERSION}_amd64.deb" \
    && rm "hurl_${HURL_VERSION}_amd64.deb" \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src

ENV PYTHONPATH=/app/src

EXPOSE 8000

CMD ["sh", "-c", "python -c \"from infra.database.seed import seed_database; seed_database()\" && uvicorn main:app --app-dir src --host 0.0.0.0 --port 8000"]
