from datetime import datetime, timedelta, timezone
import jwt
import pytest
from sqlmodel import select
from app.models import Quote_db, User_DB
from app.services.auth import SECRET_KEY


QUOTE = {"context": "None", "author": "tutur", "content": "Hello World"}


@pytest.fixture
def headers(client):
    response = client.post("/auth/register", json={"email": "user@example.com", "password": "password"})
    return {"Authorization": f"Bearer {response.json()['token']}"}


# Ajout

def test_add_quote_validate(client, session, headers):
    response = client.post("/quote/add", headers=headers, json={**QUOTE, "date": "2026-12-29 22:00:47"})
    assert response.status_code == 201

    quote = session.exec(select(Quote_db)).one()
    assert quote.content == "Hello World"
    assert quote.author == "tutur"
    assert quote.date == datetime(2026, 12, 29, 22, 0, 47, tzinfo=timezone.utc)


def test_add_quote_without_date(client, session, headers):
    response = client.post("/quote/add", headers=headers, json=QUOTE)
    assert response.status_code == 201

    quote = session.exec(select(Quote_db)).one()
    assert quote.date is None
    assert quote.created_at is not None


def test_add_quote_without_author(client, headers):
    response = client.post("/quote/add", headers=headers, json={"content": "Hello World"})
    assert response.status_code == 422




# Token

def test_add_quote_without_token(client):
    response = client.post("/quote/add", json=QUOTE)
    assert response.status_code == 401


def test_add_quote_invalid_token(client):
    response = client.post("/quote/add", headers={"Authorization": "Bearer asasas"}, json=QUOTE)
    assert response.status_code == 401


def test_add_quote_expired_token(client, headers):
    expired = datetime.now(timezone.utc) - timedelta(hours=1)
    token = jwt.encode({"sub": "1", "exp": expired}, SECRET_KEY, algorithm="HS256")
    response = client.post("/quote/add", headers={"Authorization": f"Bearer {token}"}, json=QUOTE)
    assert response.status_code == 401


def test_add_quote_deleted_user(client, session, headers):
    session.delete(session.exec(select(User_DB)).one())
    session.commit()
    response = client.post("/quote/add", headers=headers, json=QUOTE)
    assert response.status_code == 401
