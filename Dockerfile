FROM python:3.10-slim-bookworm

RUN apt-get update && \
    apt-get install -y openjdk-17-jdk-headless procps && \
    rm -rf /var/lib/apt/lists/*

ENV SPARK_LOCAL_IP=127.0.0.1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .