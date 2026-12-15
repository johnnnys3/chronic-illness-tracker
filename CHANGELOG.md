# Changelog

All notable changes are documented here. Format based on
[Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

### Added
- pytest suite (`tests/`) covering authentication and symptom CRUD, including
  cross-user access checks.
- GitHub Actions CI (lint + tests on Python 3.11 and 3.12).
- Pull request and issue templates, `CONTRIBUTING.md`, `.env.example`.

### Changed
- Repository renamed from `CIT` to `chronic-illness-tracker`.
- Configuration is read from environment variables (`SECRET_KEY`, `DATABASE_URL`).
- Dependencies cleaned up and split into `requirements.txt` / `requirements-dev.txt`.

### Fixed
- Symptom pages referenced non-existent templates and un-namespaced endpoints.
- Symptom form was missing `treatment` and `dose` inputs required by the route.
- Users could edit or delete other users' symptoms by guessing an id.

### Removed
- Committed `venv/`, `__pycache__/` and SQLite database files.

### Security
- Earlier history still contains the removed virtualenv and a SQLite file with one
  user record (hashed password). If that password was used elsewhere, change it.
