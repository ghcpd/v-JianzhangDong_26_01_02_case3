import pytest
from app import post, storage


def setup_function(fn):
    # Clear storage posts
    # Access underlying module storage structure via API
    # Since storage uses internal lock, rely on API
    storage._data_store['posts'].clear()


def test_create_post_requires_admin():
    with pytest.raises(PermissionError):
        post.create_post('t', 'c', 'USER')


def test_create_and_list_posts():
    storage._data_store['posts'].clear()
    p = post.create_post('Title', 'Body', 'ADMIN')
    assert isinstance(p, dict)
    posts = post.list_posts()
    assert any(p['title'] == 'Title' for p in posts)
