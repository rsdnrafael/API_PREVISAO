from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_predict_ok():
    payload = {"features":[0,0,0,0,0,0]}
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "prediction" in data
    assert data["model_version"] == "dummy"

    #resp = client.get("/health") 
    #assert resp.status_code == 200
    #data = resp.json()
    #assert "status" in data
    #assert data["status"] == "ok"
