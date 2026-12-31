from app.routes.auth import register
from app.schema.auth import RegisterData
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


# Register

def test_register_valide():
    response= client.post("/auth/register", json={"email": "test@test.com", "password": "password1234"})
    assert response.status_code == 201




def test_register_invald_mail():
    response = client.post("/auth/register", json={"email": "test", "password": "password1234"})
    assert response.status_code == 422



def test_register_to_short_password():
    response = client.post("/auth/register", json={"email": "test@test.com", "password": "pass"})
    assert response.status_code == 422


def test_register_mail_already_use():
    response = client.post("/auth/register", json={"email": "prout@test.com", "password": "password"})
    assert response.status_code == 409




# Login

def test_login_validate():
    response = client.post("/auth/login", json={"email": "prout@test.com", "password": "password"})
    assert response.status_code == 201


def test_login_unknow_mail():
    response = client.post("/auth/login", json={"email": "test@test.com", "password": "password"})
    assert response.status_code == 401


def test_login_bad_password():
    response = client.post("/auth/login", json={"email": "prout@test.com", "password": "password123"})
    assert response.status_code == 401


