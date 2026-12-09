from rest_framework.test import APIClient

def test_health_check_returns_200():
    res = APIClient().get("/api/health/")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"
