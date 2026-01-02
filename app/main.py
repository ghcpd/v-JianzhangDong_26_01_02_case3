# main.py
import logging
from .user import register_user, login_user
from .post import create_post, list_posts

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

def main() -> None:
    for i in range(3):
        username = f'user{i}'
        try:
            register_user(username, 'password123')
            ok = login_user(username, 'password123')
            logger.info('%s logged in: %s', username, ok)
        except Exception as exc:
            logger.exception('user setup failed for %s', username)

    post = create_post('Hello World', 'This is the first post', 'ADMIN')
    logger.info('Created post: %s', post)
    logger.info('Posts: %s', list_posts())

if __name__ == '__main__':
    main()
