from fastapi.testclient import TestClient
from main2 import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello my name is Harinder singh"}

def test_about():
    response = client.get("/about")
    assert response.status_code == 200
    assert response.json() == {"message" : "I am 21 years old"}

def test_user():
    response = client.get("/users")
    assert response.status_code == 200
    data = response.json()
    assert "user_id" in data
    assert isinstance(data["user_id"],int)