from app.routes.auth import register
from app.schema.auth import RegisterData
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


# Register

def test_add_quote_validate():
    token = client.post("/auth/register", json={"email": "user@example.com", "password": "password"}).content

    response = client.post(
    "/quote/add",
    params={"token": token},
    json={"date": "2026-12-29 22:00:47", "context": "None", "author":"tutur" , "content": "Hello World"},)

    assert response.status_code == 201


def test_add_quote_unknow_token():
    response = client.post(
        "/quote/add",
        params={"token": "asasas"},
        json={"date": "2026-12-29 22:00:47", "context": "None", "author":"tutur" , "content": "Hello World"},)

    assert response.status_code == 401



def test_delete_quote_validate():
    response = client.delete("/quote/1", params={"token": "abc"})
    assert response.status_code == 204


def test_delete_unknow_quote():
    response = client.delete("/quote/0", params={"token": "abc"})
    assert response.status_code == 404


def test_delete_quote_not_owner():
    response = client.delete("/quote/1", params={"token": "abd"})
    assert response.status_code == 403