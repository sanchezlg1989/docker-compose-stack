# --- Build stage ---
FROM python:3.12-slim AS builder

WORKDIR /app

# Instalar dependencias en una capa separada para aprovechar el cache
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# --- Runtime stage ---
FROM python:3.12-slim

WORKDIR /app

# Copiar dependencias desde build stage
COPY --from=builder /install /usr/local

# Crear usuario no-root por seguridad
RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

COPY app.py .

USER appuser

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
