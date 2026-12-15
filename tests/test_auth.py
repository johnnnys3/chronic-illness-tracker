from app.models import User


def test_index_redirects_anonymous_to_login(client):
    response = client.get("/")
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_register_creates_user_with_hashed_password(client, app):
    response = client.post(
        "/register",
        data={
            "username": "bob",
            "email": "bob@example.com",
            "password": "longenough1",
            "confirm_password": "longenough1",
        },
    )
    assert response.status_code == 302
    created = User.query.filter_by(username="bob").one()
    assert created.password != "longenough1"


def test_register_rejects_short_password(client, app):
    client.post(
        "/register",
        data={
            "username": "bob",
            "email": "bob@example.com",
            "password": "short",
            "confirm_password": "short",
        },
    )
    assert User.query.filter_by(username="bob").first() is None


def test_login_succeeds_with_valid_credentials(client, user):
    response = client.post("/login", data={"username": "alice", "password": "correct-horse"})
    assert response.status_code == 302


def test_login_fails_with_wrong_password(client, user):
    response = client.post(
        "/login",
        data={"username": "alice", "password": "wrong"},
        follow_redirects=True,
    )
    assert b"Login failed" in response.data


def test_logout_requires_login(client):
    assert client.get("/logout").status_code == 302


def test_protected_pages_redirect_anonymous(client):
    for path in ("/symptoms", "/symptoms/list", "/profile", "/dashboard"):
        response = client.get(path)
        assert response.status_code == 302, path
        assert "/login" in response.headers["Location"], path
