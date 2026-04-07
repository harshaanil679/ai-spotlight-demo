import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.utils.file_utils import read_storage_file

client = TestClient(app)


def test_serve_normal_file():
    response = client.get("/files/sample.txt")
    assert response.status_code == 200
    assert "Hello from storage" in response.text


def test_path_traversal_blocked():
    # Tests the utility directly — httpx normalizes "../" in URLs before sending.
    # "../../../README.md" escapes storage and reaches the repo root README.
    # Will FAIL on buggy code (file is read); passes once traversal is blocked.
    with pytest.raises(PermissionError):
        read_storage_file("../../../README.md")


def test_absolute_path_blocked():
    # Expects 400 — will FAIL until file_utils.py blocks absolute paths
    response = client.get("/files//etc/passwd")
    assert response.status_code == 400
