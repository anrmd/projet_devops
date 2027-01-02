import pytest
from fastapi import HTTPException
from sqlmodel import select
from app.dependencies import check_admin
from app.models import User_DB


# Register

def test_register_valide(client):
    response = client.post("/auth/register", json={"email": "user@example.com", "password": "password"})
    assert response.status_code == 201



def test_register_invald_mail(client):
    response = client.post("/auth/register", json={"email": "test", "password": "password1234"})
    assert response.status_code == 422



def test_register_to_short_password(client):
    response = client.post("/auth/register", json={"email": "test@test.com", "password": "pass"})
    assert response.status_code == 422


def test_register_mail_already_use(client):
    client.post("/auth/register", json={"email": "user@example.com", "password": "password"})
    response = client.post("/auth/register", json={"email": "user@example.com", "password": "password"})
    assert response.status_code == 409




# Login

def test_login_validate(client):
    client.post("/auth/register", json={"email": "user@example.com", "password": "password"})
    response = client.post("/auth/login", json={"email": "user@example.com", "password": "password"})
    assert response.status_code == 201


def test_login_unknow_mail(client):
    response = client.post("/auth/login", json={"email": "user@example.com", "password": "password"})
    assert response.status_code == 401


def test_login_bad_password(client):
    client.post("/auth/register", json={"email": "user@example.com", "password": "password"})
    response = client.post("/auth/login", json={"email": "user@example.com", "password": "password123"})
    assert response.status_code == 401




# Mots de passe

def test_password_is_hashed(client, session):
    client.post("/auth/register", json={"email": "user@example.com", "password": "password"})
    user = session.exec(select(User_DB)).one()
    assert user.password_hash != "password"
    assert user.password_hash.startswith("$argon2")




# Admin

def test_check_admin_validate():
    admin = User_DB(email="admin@example.com", password_hash="x", is_admin=True)
    assert check_admin(user=admin) is admin


def test_check_admin_not_admin():
    user = User_DB(email="user@example.com", password_hash="x")
    with pytest.raises(HTTPException) as error:
        check_admin(user=user)
    assert error.value.status_code == 403
