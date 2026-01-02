"""Post management API.

Fixes and improvements:
- Uses the central storage backend
- Returns structured data (dict) and raises on permission errors
- Avoids leaking internal mutable state
"""
from __future__ import annotations

from datetime import datetime
from typing import List, Dict, Any

from app import storage


class Role:
    ADMIN = "ADMIN"
    USER = "USER"


def create_post(title: str, content: str, user_role: str) -> Dict[str, Any]:
    if user_role != Role.ADMIN:
        raise PermissionError("user does not have permission to create posts")
    if not title or not isinstance(title, str):
        raise ValueError("title must be a non-empty string")
    post = {
        "id": len(storage.storage.list_posts()) + 1,
        "title": title,
        "content": content,
        "created_at": datetime.utcnow().isoformat() + "Z",
    }
    storage.storage.save_post(post["id"], post)
    return dict(post)


def list_posts() -> List[Dict[str, Any]]:
    return storage.storage.list_posts()
