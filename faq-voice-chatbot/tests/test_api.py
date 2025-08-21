from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json().get('status') == 'ok'

def test_ask():
    r = client.post('/api/ask', json={'query': 'How can I contact sales?'})
    assert r.status_code == 200
    data = r.json()
    assert 'answer' in data
    assert isinstance(data['score'], float)
