from app import main, user, storage


def test_integration_flow():
    # clear any previous state
    user.users_db.clear()
    storage._data_store['posts'].clear()

    # create user and post
    assert user.register_user('intuser', 'integration1')
    assert user.login_user('intuser', 'integration1')
    post = main.create_post('I', 'integration', 'ADMIN') if hasattr(main, 'create_post') else None
    # main module doesn't expose create_post; instead call via app.post
    from app import post as postmod
    post = postmod.create_post('I', 'integration', 'ADMIN')
    assert post['title'] == 'I'
    assert len(postmod.list_posts()) >= 1
