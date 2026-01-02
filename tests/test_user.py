from app.user import register_user, login_user


def test_register_and_login_success():
    assert register_user("alice", "s3cr3t")
    assert login_user("alice", "s3cr3t")


def test_register_duplicate():
    assert register_user("bob", "pw")
    assert not register_user("bob", "pw2")


def test_login_wrong_password():
    register_user("carol", "p")
    assert not login_user("carol", "wrong")
