import pytest
import app.main as main


@pytest.fixture
def client():
    main.app.config["TESTING"] = True

    with main.app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "service" in response.get_json()
    assert "version" in response.get_json()


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_readiness_success(client, monkeypatch):
    monkeypatch.setattr(main, "IS_READY", True)

    response = client.get("/ready")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ready"


def test_readiness_failure(client, monkeypatch):
    monkeypatch.setattr(main, "IS_READY", False)

    response = client.get("/ready")

    assert response.status_code == 503
    assert response.get_json()["status"] == "not ready"


def test_invalid_endpoint(client):
    response = client.get("/invalid")

    assert response.status_code == 404
