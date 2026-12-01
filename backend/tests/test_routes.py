from app import create_app


class TestConfig:
    TESTING = True
    NAFDAC_BASE_URL = "https://example.invalid/"
    NAFDAC_TIMEOUT = 1.0
    NAFDAC_MAX_RESULTS = 10


def test_health():
    app = create_app(TestConfig)

    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.get_json()["ok"] is True


def test_verify_requires_a_query():
    app = create_app(TestConfig)

    response = app.test_client().post("/api/verify", json={})

    assert response.status_code == 400
    assert "nafdac_number" in response.get_json()["error"]
