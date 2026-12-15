import os

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)


def db():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=3,
    )


@app.get("/api/health")
def health():
    return "ok - TP8 GitOps V2 - Hassan El Khatoury"


@app.get("/api/visites")
def visites():
    with db() as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS visites "
            "(id serial, t timestamptz default now())"
        )
        connection.execute("INSERT INTO visites DEFAULT VALUES")
        count = connection.execute("SELECT count(*) FROM visites").fetchone()[0]

    result = {"pod": os.environ.get("HOSTNAME"), "visites": count}
    if os.environ.get("API_VERSION") == "2.0":
        result["version"] = "2.0"
    return jsonify(result)


@app.get("/api/cpu")
def cpu():
    return str(sum(i * i for i in range(2_000_000)))

# TP8 - CI/CD with GitHub Actions and GitOps

