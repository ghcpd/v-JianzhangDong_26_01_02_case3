import pytest

from app import storage


@pytest.fixture(autouse=True)
def clear_storage():
    """Ensure storage is clean for each test."""
    storage.storage.clear()
    yield
    storage.storage.clear()
