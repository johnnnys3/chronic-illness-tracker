"""Shared pytest fixtures: an isolated in-memory app, client, and a logged-in user."""
import pytest
from werkzeug.security import generate_password_hash

from app import create_app, db
from app.models import User
from config import TestingConfig


@pytest.fixture()
def app():
    app = create_app(TestingConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


def make_user(username="alice", email="alice@example.com", password="correct-horse"):
    user = User(
        username=username,
        email=email,
        password=generate_password_hash(password, method="pbkdf2:sha256"),
    )
    db.session.add(user)
    db.session.commit()
    return user


@pytest.fixture()
def user(app):
    return make_user()


@pytest.fixture()
def auth_client(client, user):
    client.post("/login", data={"username": "alice", "password": "correct-horse"})
    return client
