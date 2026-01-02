from app import storage


def test_save_and_get_user():
    storage._data_store["users"].clear()
    storage.save_user("u1", {"name": "u1"})
    assert storage.get_user("u1")["name"] == "u1"


def test_save_and_get_post():
    storage._data_store["posts"].clear()
    pid = storage.save_post("p1", {"id": "p1", "title": "t"})
    posts = storage.get_posts()
    assert any(p["id"] == "p1" for p in posts)
    assert pid == "p1"
