from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


app = Flask(__name__)

app.secret_key = "dev-secret-key"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///donetrail.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    done = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now)

    def __repr__(self):
        return f"<Task {self.id}: {self.title}>"

@app.route("/")
def index():
    status = request.args.get("status", "all")

    if status == "active":
        tasks = Task.query.filter_by(done=False).order_by(Task.id.desc()).all()
    elif status == "done":
        tasks = Task.query.filter_by(done=True).order_by(Task.id.desc()).all()
    else:
        tasks = Task.query.order_by(Task.id.desc()).all()

    return render_template("index.html", tasks=tasks, status=status)


@app.route("/add", methods=["POST"])
def add_task():
    """Добавляет новую задачу"""

    title = request.form.get("title", "").strip()

    if not title:
        flash("Task title cannot be empty.", "error")
        return redirect(url_for("index"))


    task = Task(title=title)

    db.session.add(task)
    db.session.commit()

    flash("Task added successfully.", "success")
    return redirect(url_for("index"))


@app.route("/done/<int:task_id>")
def mark_done(task_id):
    """Отмечает задачу как выполненную"""

    task = db.session.get(Task, task_id)

    if task is None:
        flash("Task not found.", "error")
        return redirect(url_for("index"))

    task.done = True

    db.session.commit()

    flash("Task marked as completed.", "success")
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    """Удаляет задачу"""

    task = db.session.get(Task, task_id)

    if task is None:
        flash("Task not found.", "error")
        return redirect(url_for("index"))

    db.session.delete(task)
    db.session.commit()

    flash("Task deleted.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)