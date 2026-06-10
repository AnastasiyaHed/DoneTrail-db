# DoneTrail-db

DoneTrail-db is a small Flask web application for creating, tracking and completing personal tasks.

This version stores tasks in a SQLite database using Flask-SQLAlchemy.

---

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Filter tasks by status: all, active, completed
- Store data in SQLite database
- Use Flask flash messages
- Basic HTML/CSS interface

---

## Technologies

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Jinja2
- HTML
- CSS

---

## Project Structure

```text
donetrail-db/
│
├── app.py
├── requirements.txt
├── README.md
│
├── instance/
│   └── donetrail.db
│
├── static/
│   └── css/
│       └── style.css
│
└── templates/
    ├── base.html
    └── index.html
```

---

## Installation

Create and activate a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

If `requirements.txt` has not been created yet:

```bash
pip install flask flask-sqlalchemy
pip freeze > requirements.txt
```

---

## Usage

Run the application:

```bash
python app.py
```

Open in browser:

```text
http://127.0.0.1:5000/
```

The SQLite database will be created automatically on first run.

---

## Routes

| Route | Method | Description |
|---|---:|---|
| `/` | GET | Shows the task list |
| `/?status=active` | GET | Shows active tasks |
| `/?status=done` | GET | Shows completed tasks |
| `/add` | POST | Adds a new task |
| `/done/<task_id>` | GET | Marks a task as completed |
| `/delete/<task_id>` | GET | Deletes a task |

---

## What This Project Demonstrates

- Flask application structure
- Working with routes and templates
- Handling form data
- Using Flask-SQLAlchemy ORM
- Creating and querying database records
- Filtering data by status
- Basic CRUD operations