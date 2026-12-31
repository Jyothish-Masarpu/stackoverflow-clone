# Stack Overflow Clone

A Question and Answer web application built using **Python, Django, and PostgreSQL**, where developers can ask questions, share answers, discuss solutions, and help each other.

## Project Documentation

- [User Personas](documents/user-personas.md)
- [User Stories](documents/user-stories.md)
- [ER Diagram](documents/er-diagram.md)

## Tech Stack

- **Backend:** Python, Django
- **Database:** PostgreSQL
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** Render
- **Version Control:** Git and GitLab

## Project Structure

```text
stackoverflow-clone/
├── documents/
│   ├── user-personas.md
│   ├── user-stories.md
│   └── er-diagram.md
├── stackoverflow/
├── questions/
├── users/
├── templates/
├── static/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Local Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd stackoverflow-clone
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Configure the following environment variables:

- `SECRET_KEY`
- `DEBUG`
- `DATABASE_URL`

Use appropriate local development settings.

### 5. Run database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

## Deployment – Render

The application will be deployed using Render.

**Build Command:**

```bash
pip install -r requirements.txt && python manage.py migrate
```

**Start Command:**

```bash
gunicorn stackoverflow.wsgi:application
```

**Environment Variables:**

- `DATABASE_URL`
- `SECRET_KEY`
- `DEBUG=False`

Additional production settings will be configured during deployment.

## Project Status

Initial project setup and requirement documentation are in progress.
