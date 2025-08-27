import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.repository import InMemoryProductRepository
from app.deps import _repo

# override the repo singleton with a fresh InMemory repository for each test session
@pytest.fixture(autouse=True)
def setup_repo(monkeypatch):
    # create fresh repo
    repo = InMemoryProductRepository()
    # monkeypatch the internal _repo used by deps so app uses this instance
    import app.deps as deps_mod
    deps_mod._repo = repo
    yield
    deps_mod._repo = None

@pytest.fixture
def client():
    from fastapi.testclient import TestClient
    return TestClient(app)
