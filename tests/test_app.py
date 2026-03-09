import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import app
import pytest


@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_status(client):
    rv = client.get('/status')
    assert rv.status_code == 200
    assert rv.get_json() == {"status": "ok"}

def test_quotes(client):
    rv = client.get('/quotes')
    assert rv.status_code == 200
    data = rv.get_json()
    assert "local_quotes" in data or isinstance(data, list)