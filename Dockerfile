# СТАДИЯ 1: builder - устанавливаем зависимости
FROM python:3.11-slim AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# СТАДИЯ 2: runtime - финальный образ

FROM python:3.11-slim AS runtime

RUN useradd --create-home appuser

WORKDIR /app

COPY --from=builder /install /usr/local
COPY app.py .

USER appuser


EXPOSE 5000

CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "app:app"]