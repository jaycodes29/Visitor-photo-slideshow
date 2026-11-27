import app as module

def test_health():
    client = module.app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_missing_consent():
    client = module.app.test_client()
    response = client.post("/api/upload", data={"name":"Test Visitor"})
    assert response.status_code == 400
    assert "Consent" in response.json["error"]

def test_empty_name():
    client = module.app.test_client()
    response = client.post("/api/upload", data={"name":" ", "consent":"yes"})
    assert response.status_code == 400
    assert "name" in response.json["error"].lower()
