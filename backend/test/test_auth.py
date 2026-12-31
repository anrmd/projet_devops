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


