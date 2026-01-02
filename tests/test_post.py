import pytest
from app import post, storage


def setup_function():
    # clear storage between tests
    storage._data_store["posts"].clear()


def test_create_post_permission_denied():
    with pytest.raises(PermissionError):
        post.create_post("t", "c", "USER")


def test_create_and_list_post():
    storage._data_store["posts"].clear()
    res = post.create_post("title", "content", "ADMIN")
    assert res.get("status") == "created"
    posts = post.list_posts()
    assert len(posts) == 1
    assert posts[0]["title"] == "title"
