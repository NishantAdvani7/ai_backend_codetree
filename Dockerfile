FROM python:3.13 AS builder

WORKDIR /app

COPY ./python_AI_and_backend_code/requirements.txt .

RUN pip install -r requirements.txt

COPY ./python_AI_and_backend_code .
COPY ./study_pdf ./study_pdf


WORKDIR /app/AI
RUN python app.py
WORKDIR /app


FROM python:3.13-slim

WORKDIR /app

COPY --from=builder /usr/local/lib/python3.13/site-packages /usr/local/lib/python3.13/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

COPY --from=builder /app .


ENTRYPOINT ["uvicorn"]
CMD ["uvicorn", "backend.app:socket_app", "--host", "0.0.0.0", "--port", "${PORT:-7860}"]