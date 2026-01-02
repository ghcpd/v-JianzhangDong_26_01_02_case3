from app import storage


def setup_function(fn):
    storage._data_store['posts'].clear()


def test_save_and_get_posts():
    storage._data_store['posts'].clear()
    storage.save_post({'title': 'X', 'content': 'Y'})
    assert len(storage.get_all_posts()) == 1
    assert storage.get_all_posts()[0]['title'] == 'X'
