# post.py
"""Post API that delegates storage to `storage.py` and enforces permissions."""
from uuid import uuid4
from typing import Dict, List
from app.storage import save_post, get_posts


def create_post(title: str, content: str, user_role: str) -> Dict[str, str]:
    """Create a post if the user has ADMIN role.

    Raises PermissionError on insufficient privileges.
    Returns a dict with the created post id.
    """
    if user_role != "ADMIN":
        raise PermissionError("Permission denied")
    post_id = str(uuid4())
    post = {"id": post_id, "title": title, "content": content}
    save_post(post_id, post)
    return {"id": post_id, "status": "created"}


def list_posts() -> List[Dict[str, str]]:
    """Return a shallow copy of stored posts."""
    return get_posts()

