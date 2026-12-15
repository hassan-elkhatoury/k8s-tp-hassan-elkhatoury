FROM python:3.12-slim
RUN pip install --no-cache-dir flask gunicorn "psycopg[binary]"
WORKDIR /app
COPY app.py .
ARG API_VERSION=1.0
ENV API_VERSION=${API_VERSION}
USER 1000
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app"]
