FROM python:3.13-slim

WORKDIR /app

RUN pip install "litellm[proxy]"

copy . .

CMD ["sh", "-c", "litellm --config config.yaml --host 0.0.0.0 --port ${PORT:-4000}"]