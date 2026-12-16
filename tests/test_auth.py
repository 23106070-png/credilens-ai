from sqlalchemy import select

from backend.app.models import AuditLog

PASSWORD = "Str0ng!pass"


def register(client, email="a@example.com", **extra):
    body = {"email": email, "full_name": "Test User", "password": PASSWORD, **extra}
    return client.post("/auth/register", json=body)


def login(client, email="a@example.com", password=PASSWORD):
    return client.post("/auth/login", data={"username": email, "password": password})


def audit_actions(db_session):
    with db_session() as db:
        return [a.action for a in db.scalars(select(AuditLog).order_by(AuditLog.id))]


def test_register_creates_applicant_without_exposing_password(client):
    response = register(client)
    assert response.status_code == 201
    body = response.json()
    assert body["email"] == "a@example.com"
    assert body["roles"] == ["applicant"]
    assert "password" not in body and "hashed_password" not in body


def test_register_ignores_requested_roles(client):
    response = register(client, roles=["admin"])
    assert response.status_code == 201
    assert response.json()["roles"] == ["applicant"]


def test_duplicate_email_rejected(client):
    assert register(client).status_code == 201
    assert register(client, email="A@Example.com").status_code == 409


def test_weak_password_rejected(client):
    response = client.post(
        "/auth/register",
        json={"email": "b@example.com", "full_name": "B", "password": "short"},
    )
    assert response.status_code == 422


def test_login_and_me(client, db_session):
    register(client)
    response = login(client)
    assert response.status_code == 200
    token = response.json()["access_token"]
    me = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == "a@example.com"
    assert audit_actions(db_session) == ["user.register", "user.login"]


def test_wrong_password_rejected_and_audited(client, db_session):
    register(client)
    assert login(client, password="wrong-password").status_code == 401
    assert login(client, email="nobody@example.com").status_code == 401
    assert audit_actions(db_session) == [
        "user.register", "user.login_failed", "user.login_failed",
    ]


def test_me_requires_token(client):
    assert client.get("/auth/me").status_code == 401
    bad = {"Authorization": "Bearer not-a-real-token"}
    assert client.get("/auth/me", headers=bad).status_code == 401
