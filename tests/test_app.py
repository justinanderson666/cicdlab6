import pytest
from app.app import app as flask_app

@pytest.fixture
def client():
    flask_app.testing = True
    with flask_app.test_client() as client:
        yield client


def test_index(client):
    r = client.get('/')
    assert r.status_code == 200
    assert b"Lab 06" in r.data


def test_health(client):
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json == {'status': 'ok'}
