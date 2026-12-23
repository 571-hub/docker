import os

import psycopg
from flask import Flask, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)
TITLE_MAX = 120


def get_connection():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


def get_announcements():
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, title, body, created_at FROM announcements ORDER BY id"
        ).fetchall()


def render_page(error=None, title="", body="", status=200):
    page = render_template(
        "index.html",
        items=get_announcements(),
        error=error,
        title=title,
        body=body,
        title_max=TITLE_MAX,
        created=request.args.get("created"),
    )
    return page, status


@app.get("/")
def index():
    return render_page()


@app.post("/add")
def add():
    title = request.form.get("title", "").strip()
    body = request.form.get("body", "").strip()

    if not title or not body:
        return render_page("Заповніть обидва поля.", title, body, 400)
    if len(title) > TITLE_MAX:
        return render_page(f"Заголовок довший за {TITLE_MAX} символів.", title, body, 400)

    # Параметризований запит: значення передаються окремо від тексту SQL
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO announcements (title, body) VALUES (%s, %s)",
            (title, body),
        )
    return redirect(url_for("index", created=1))


@app.get("/api/announcements")
def api_announcements():
    return jsonify(
        [
            {"id": i, "title": t, "body": b, "created_at": c.isoformat()}
            for i, t, b, c in get_announcements()
        ]
    )
