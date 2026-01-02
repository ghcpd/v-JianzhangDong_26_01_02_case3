"""Small demo CLI for the example app.

Made deterministic and package-friendly so tests can import `app.main`.
"""
from __future__ import annotations

import logging
from typing import Union

from app.user import register_user, login_user
from app.post import create_post, list_posts, Role


logger = logging.getLogger(__name__)


def main(run_demo: bool = True) -> int:
    """Run a small demo sequence. Returns 0 on success, non-zero otherwise."""
    try:
        if run_demo:
            for i in range(3):
                username = f"user{i}"
                register_user(username, "password123")
                assert login_user(username, "password123")
            post = create_post("Hello World", "This is the first post", Role.ADMIN)
            logger.info("created post: %s", post["title"])
            _ = list_posts()
        return 0
    except Exception as exc:
        logger.exception("demo failed: %s", exc)
        return 1


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    raise SystemExit(main())
