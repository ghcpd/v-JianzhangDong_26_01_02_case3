import pytest
from app import user


def test_register_and_login_success():
    user.users_db.clear()
    assert user.register_user("alice", "s3curePass") is True
    assert user.login_user("alice", "s3curePass") is True


def test_register_duplicate():
    user.users_db.clear()
    assert user.register_user("bob", "password123") is True
    assert user.register_user("bob", "password123") is False


def test_password_requirements():
    user.users_db.clear()
    with pytest.raises(ValueError):
        user.register_user("u", "short")


def test_login_wrong_password():
    user.users_db.clear()
    user.register_user("carol", "longenough")
    assert user.login_user("carol", "wrong") is False
