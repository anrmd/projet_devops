from app.routes.auth import register
from app.schema.auth import RegisterData
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


# Register

def test_add_quote():
    response = client.post(
    "/quote/add",
    params={"token": "9"},
    json={"date": "2026-12-29 22:00:47", "context": "None", "content": "Hello World"},)

    
    assert response.status_code == 201




def test_delete_quote():
    response = client.post("/quote/delete", params={"quote_id": "1"})

    assert response.status_code == 201
