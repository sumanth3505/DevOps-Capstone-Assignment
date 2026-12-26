import pytest
from app import app


def test_hello_route(tmp_path, monkeypatch):
    # Point DATA_DIR to a temporary directory for this test run
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    monkeypatch.setenv("GREETING", "Hello from pytest!")

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello from pytest!" in response.data
    assert b"Visits: 1" in response.data
    assert (tmp_path / "log.txt").exists()
