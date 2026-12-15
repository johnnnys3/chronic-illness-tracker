# Chronic Illness Tracker

![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-unspecified-lightgrey)

A Flask web application that helps users track chronic illness symptoms, treatments, and possible environmental triggers over time. The project focuses on personal health logging, trend visibility, and a simple dashboard experience for understanding symptom patterns.

## Features

- Secure user registration and login
- Daily symptom tracking with severity levels and notes
- Treatment and trigger logging
- Dashboard visualizations for spotting trends
- Profile management for user-specific data
- Modular Flask structure with templates, static assets, routes, and database models

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Bootstrap
- Chart.js

## Getting Started

```bash
git clone https://github.com/johnnnys3/chronic-illness-tracker.git
cd chronic-illness-tracker
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then set SECRET_KEY
flask db upgrade            # create the SQLite database
flask run
```

Open `http://127.0.0.1:5000`, register an account, then log symptoms, treatments and triggers.

### Configuration

| Variable | Purpose | Default |
|---|---|---|
| `SECRET_KEY` | Flask session / CSRF signing key | insecure dev key (set your own) |
| `DATABASE_URL` | SQLAlchemy database URI | `sqlite:///instance/database.db` |

## Testing

```bash
pip install -r requirements-dev.txt
pytest --cov=app
ruff check .
```

Tests run against an in-memory SQLite database and cover registration, login/logout,
access control on protected pages, and symptom create/edit/delete (including that one
user cannot modify another user's data). CI runs the same checks on every push and PR.

## Project Structure

```text
.
├── app/                  # Flask application package
│   ├── __init__.py       # create_app() factory
│   ├── models.py         # User, Symptom
│   ├── routes.py         # Blueprint with all routes
│   ├── templates/        # Jinja2 templates
│   └── static/           # CSS, JS, Bootstrap
├── migrations/           # Alembic migrations (Flask-Migrate)
├── tests/                # pytest suite and shared fixtures
├── .github/              # CI workflow, PR and issue templates
├── config.py             # Config / TestingConfig
├── requirements.txt      # Runtime dependencies
├── requirements-dev.txt  # Test and lint dependencies
└── CHANGELOG.md
```

## Known Limitations

- The profile page is display-only; editing profile details is not implemented yet.
- The dashboard has no chart data wired up yet.
- Health data is stored unencrypted in SQLite; do not use with real patient data.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the branching, commit and PR workflow.

## License

No license specified.
