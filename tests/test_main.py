from app import main


def test_run_demo():
    summary = main.run_demo()
    assert summary["users_created"] == 10
    assert summary["users_logged_in"] == 10
    assert summary["posts_created"] == 1
    assert isinstance(summary["posts"], list)
