import pytest

from app.post import create_post, list_posts, Role


def test_create_post_admin():
    post = create_post("t", "c", Role.ADMIN)
    assert post["title"] == "t"
    assert len(list_posts()) == 1


def test_create_post_non_admin():
    with pytest.raises(PermissionError):
        create_post("t", "c", Role.USER)
