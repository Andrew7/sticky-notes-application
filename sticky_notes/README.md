# 🗒️ Sticky Notes Application

A Django web application for creating, viewing, editing, and deleting sticky notes. Built as part of the HyperionDev Software Engineering Bootcamp.

---

## 📋 Table of Contents

- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [Using the Application](#using-the-application)
- [Running the Tests](#running-the-tests)
- [Admin Panel](#admin-panel)

---

## Project Structure

```
sticky_notes/
├── manage.py
├── requirements.txt
├── README.md
├── notes/
│   ├── migrations/
│   ├── static/
│   │   └── notes/
│   │       └── styles.css
│   ├── templates/
│   │   ├── base.html
│   │   └── notes/
│   │       ├── note_list.html
│   │       ├── note_detail.html
│   │       └── note_form.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── test_create_note.py
│   ├── test_read_note.py
│   ├── test_update_note.py
│   ├── test_delete_note.py
│   ├── urls.py
│   └── views.py
└── sticky_notes/
    ├── __init__.py
    ├── asgi.py
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

---

## Prerequisites

Make sure you have the following installed before proceeding:

- **Python 3.10+** — [Download here](https://www.python.org/downloads/)
- **pip** — comes bundled with Python

To verify your Python installation, run:

```bash
python --version
```

---

## Installation & Setup

Follow these steps in order from your terminal.

### 1. Clone or download the project

If you received this as a zip file, extract it to a folder of your choice.  
Then open a terminal and navigate into the project folder:

```bash
cd path/to/sticky_notes
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` appear at the start of your terminal prompt.

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Collect static files (CSS)

```bash
python manage.py collectstatic
```

Type `yes` when prompted.

---

## Running the Application

Start the Django development server:

```bash
python manage.py runserver
```

Open your browser and go to:

```
http://127.0.0.1:8000/
```

To stop the server, press `CTRL+C` in the terminal.

---

## Using the Application

| Action | URL |
|---|---|
| View all notes | `http://127.0.0.1:8000/` |
| Create a new note | `http://127.0.0.1:8000/note/new/` |
| View a note | `http://127.0.0.1:8000/note/<id>/` |
| Edit a note | `http://127.0.0.1:8000/note/<id>/edit/` |
| Delete a note | `http://127.0.0.1:8000/note/<id>/delete/` |

Replace `<id>` with the numeric ID of the note.

---

## Running the Tests

Make sure your virtual environment is active and you are inside the project directory (where `manage.py` is).

### Run all 4 tests at once

```bash
python manage.py test notes
```

### Run a specific test file

```bash
python manage.py test notes.test_create_note
python manage.py test notes.test_read_note
python manage.py test notes.test_update_note
python manage.py test notes.test_delete_note
```

### Run with verbose output (recommended)

```bash
python manage.py test notes --verbosity=2
```

### Expected output

```
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
test_create_note_page_loads ... ok
test_create_note_with_valid_data ... ok
test_create_note_with_missing_title ... ok
...
----------------------------------------------------------------------
Ran 23 tests in 0.523s

OK
Destroying test database...
```

> **Note:** Django automatically creates and destroys a temporary test
> database when running tests. Your real database is never affected.

---

## Admin Panel

To manage notes directly through the Django admin interface:

### 1. Create a superuser account

```bash
python manage.py createsuperuser
```

Enter a username, email, and password when prompted.

### 2. Start the server and log in

```bash
python manage.py runserver
```

Go to `http://127.0.0.1:8000/admin/` and log in with your superuser credentials.

---

## Troubleshooting

**`ModuleNotFoundError: No module named 'django'`**  
→ Your virtual environment is not active. Run `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (macOS/Linux) and try again.

**`No such table: notes_note`**  
→ Migrations have not been applied. Run `python manage.py migrate`.

**Static files (CSS) not loading**  
→ Run `python manage.py collectstatic` and confirm `STATICFILES_DIRS` is set correctly in `settings.py`.
