from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


def test_serve_normal_file():
    response = client.get("/files/sample.txt")
    assert response.status_code == 200
    assert "Hello from storage" in response.text


def test_path_traversal_blocked():
    # Expects 400 — will FAIL until file_utils.py blocks traversal sequences
    response = client.get("/files/../README.md")
    assert response.status_code == 400


def test_absolute_path_blocked():
    # Expects 400 — will FAIL until file_utils.py blocks absolute paths
    response = client.get("/files//etc/passwd")
    assert response.status_code == 400
