from app import app
client = app.test_client()
def test_home(): assert client.get('/').status_code == 200
def test_health(): assert client.get('/health').json["status"] == "healthy"
def test_get_wells(): assert len(client.get('/api/wells').json) >= 2
def test_create_well():
    res = client.post('/api/wells', json={"name": "Well-03", "depth": 2800, "gas": 9.1})
    assert res.status_code == 201
def test_create_without_name_returns_400(): assert client.post('/api/wells', json={}).status_code == 400
def test_alerts(): assert client.get('/api/alerts').status_code == 200
def test_invalid_route(): assert client.get('/nope').status_code == 404
