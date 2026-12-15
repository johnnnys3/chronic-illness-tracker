# Contributing

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env
```

## Workflow
1. Create a branch from `main`: `feat/<topic>`, `fix/<topic>` or `chore/<topic>`.
2. Make small, focused commits using [Conventional Commits](https://www.conventionalcommits.org/)
   (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
3. Run the checks locally before pushing:
   ```bash
   ruff check .
   pytest --cov=app
   ```
4. Open a pull request using the template. CI must pass before merging.

## Tests
- Tests live in `tests/` and use an in-memory SQLite database (`TestingConfig`).
- Every bug fix should come with a test that fails without the fix.
- Never commit `.env`, `*.db`, or virtual environments.
