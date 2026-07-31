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

## Installation

```bash
git clone https://github.com/johnnnys3/CIT.git
cd CIT
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
flask run
```

Then open `http://127.0.0.1:5000` in your browser.

1. Create an account or log in.
2. Record symptoms, severity, treatments, and possible triggers.
3. Review dashboard charts to identify patterns.
4. Update profile details as needed.

## Project Structure

```text
.
├── app/                 # Main Flask application package
│   ├── __init__.py      # App and database initialization
│   ├── models.py        # Database models
│   ├── routes.py        # Route handlers
│   ├── templates/       # HTML templates
│   └── static/          # CSS, JavaScript, and assets
├── config.py            # Application configuration
├── requirements.txt     # Python dependencies
└── README.md
```

## Contributing

Contributions are welcome. Fork the repository, create a feature branch, and open a pull request describing your changes.

## License

No license specified.
