import pytest
from fastapi.testclient import TestClient

from taskapi.main import create_app


@pytest.fixture
def client() -> TestClient:
    """A client backed by a fresh app and an empty task store."""
    return TestClient(create_app(), raise_server_exceptions=False)
