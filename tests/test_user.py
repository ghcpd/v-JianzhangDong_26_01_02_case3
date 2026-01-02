import pytest
from app import user


def test_register_and_login():
    # Clean state
    user.users_db.clear()

    assert user.register_user('alice', 'strongpassword') is True
    assert user.login_user('alice', 'strongpassword') is True


def test_register_existing_user_returns_false():
    user.users_db.clear()
    assert user.register_user('bob', 'password123') is True
    assert user.register_user('bob', 'password123') is False


def test_password_stored_hashed():
    user.users_db.clear()
    user.register_user('charlie', 'password123')
    stored = user.users_db['charlie']
    # stored should contain salt and hash, not plain password
    assert 'salt' in stored and 'hash' in stored
    assert stored['hash'] != 'password123'


def test_register_rejects_short_password():
    user.users_db.clear()
    with pytest.raises(ValueError):
        user.register_user('shorty', '123')
