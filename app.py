import sqlite3

from flask import Flask, g, redirect, render_template, request, url_for

app = Flask(__name__)
DATABASE = "tasks.db"


def get_db():
    """Return this request's connection, opening one the first time it's asked
    for. Flask's `g` is per-request, so every request gets a fresh connection
    and we never share one across requests."""
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception):
    """Close the connection when the request ends, if one was opened."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the table if it doesn't exist yet. Safe to run every startup."""
    with app.app_context():
        db = get_db()
        with open("schema.sql") as f:
            db.executescript(f.read())
        db.commit()


@app.route("/")
def index():
    """READ: show every task, unfinished ones first."""
    tasks = get_db().execute(
        "SELECT id, title, done FROM tasks ORDER BY done ASC, id DESC"
    ).fetchall()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    """CREATE: insert a new task."""
    title = request.form["title"].strip()
    if title:
        db = get_db()
        db.execute("INSERT INTO tasks (title, done) VALUES (?, 0)", (title,))
        db.commit()
    return redirect(url_for("index"))


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit(task_id):
    """UPDATE: GET shows the form, POST saves the new title."""
    db = get_db()
    if request.method == "POST":
        title = request.form["title"].strip()
        if title:
            db.execute("UPDATE tasks SET title = ? WHERE id = ?",
                       (title, task_id))
            db.commit()
        return redirect(url_for("index"))

    task = db.execute(
        "SELECT id, title, done FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()
    if task is None:
        return redirect(url_for("index"))
    return render_template("edit.html", task=task)


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    """UPDATE: flip done between 0 and 1, done entirely in SQL."""
    db = get_db()
    db.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    db.commit()
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    """DELETE: remove one task."""
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5001)
