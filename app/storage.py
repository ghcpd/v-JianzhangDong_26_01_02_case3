from threading import RLock
from typing import Dict, List, Any

_lock = RLock()
_data_store = {
    "users": {},
    "posts": []  # list of post dicts with an `id`
}


def save_user(user_id: str, user_data: Dict[str, Any]) -> None:
    """Save or replace a user entry in the in-memory store."""
    with _lock:
        _data_store["users"][user_id] = user_data


def get_user(user_id: str):
    with _lock:
        return _data_store["users"].get(user_id)


def save_post(post_id: str, post_data: Dict[str, Any]) -> str:
    """Append a post to the store and return the post id."""
    with _lock:
        _data_store["posts"].append(post_data)
    return post_id


def get_posts() -> List[Dict[str, Any]]:
    """Return a shallow copy of all posts."""
    with _lock:
        return list(_data_store["posts"])
