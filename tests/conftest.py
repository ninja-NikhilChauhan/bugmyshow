"""Every test gets a fresh database holding show day from app/seed.py, on the demo clock."""
import pytest
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def show_day(tmp_path, monkeypatch):
    """Point the app at a new database file, load show day, and return the show ids in seed order."""
    monkeypatch.setenv("BUGMYSHOW_DB", str(tmp_path / "test.db"))
    monkeypatch.delenv("BUGMYSHOW_NOW", raising=False)
    from app.seed import seed
    return seed()


@pytest.fixture
def client():
    from app.main import app
    return TestClient(app)


@pytest.fixture
def other_client():
    """A second browser: a different guest."""
    from app.main import app
    return TestClient(app)
