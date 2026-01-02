# main.py
"""Small demo runner for the app package.

The `run_demo` function is deterministic and returns a summary dict so it can
be tested programmatically (instead of printing side-effects).
"""
from app.user import register_user, login_user
from app.post import create_post, list_posts
from typing import Dict, Any


def run_demo() -> Dict[str, Any]:
    created = 0
    logged_in = 0
    for i in range(10):
        username = f"user{i}"
        register_user(username, "password123")
        if login_user(username, "password123"):
            logged_in += 1
    # create a post as ADMIN
    post_info = create_post("Hello World", "This is the first post", "ADMIN")
    created = 1 if post_info.get("status") == "created" else 0
    return {"users_created": 10, "users_logged_in": logged_in, "posts_created": created, "posts": list_posts()}


if __name__ == "__main__":
    print(run_demo())
