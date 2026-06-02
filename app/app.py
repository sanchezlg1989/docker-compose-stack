import os
import time
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    retries = 5
    while retries > 0:
        try:
            conn = psycopg2.connect(
                host=os.environ.get("DB_HOST", "db"),
                database=os.environ.get("DB_NAME", "appdb"),
                user=os.environ.get("DB_USER", "appuser"),
                password=os.environ.get("DB_PASSWORD", "apppassword"),
            )
            return conn
        except psycopg2.OperationalError:
            retries -= 1
            time.sleep(2)
    raise Exception("No se pudo conectar a la base de datos")

@app.route("/")
def index():
    return jsonify({
        "status": "ok",
        "message": "Flask + Docker Compose stack corriendo correctamente",
        "version": "1.0.0"
    })

@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        db_status = "connected"
    except Exception as e:
        db_status = f"error: {str(e)}"

    return jsonify({
        "app": "healthy",
        "database": db_status
    })

@app.route("/visits")
def visits():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO visits (timestamp) VALUES (NOW()) RETURNING id;")
    visit_id = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM visits;")
    total = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({
        "visit_id": visit_id,
        "total_visits": total
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
