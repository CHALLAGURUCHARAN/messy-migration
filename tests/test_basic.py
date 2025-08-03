import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
from app_old import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"User Management System" in response.data

def test_create_user(client):
    response = client.post('/users', json={
        'name': 'Alice',
        'email': 'alice@example.com',
        'password': 'password123'
    })
    assert response.status_code == 200
    assert b"User created" in response.data

def test_get_all_users(client):
    response = client.get('/users')
    assert response.status_code == 200
    assert isinstance(response.data, bytes)