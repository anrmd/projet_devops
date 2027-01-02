import os
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from app.db import get_session
from app.main import app

engine = create_engine(os.environ["TEST_DATABASE_URL"])


@pytest.fixture
def client():
    SQLModel.metadata.drop_all(engine)     # vide la base de test
    SQLModel.metadata.create_all(engine)   # recrée les tables

    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)                  # le test s'exécute ici
    app.dependency_overrides.clear()


@pytest.fixture
def session(client):                       # accès direct à la base de test
    with Session(engine) as session:
        yield session
