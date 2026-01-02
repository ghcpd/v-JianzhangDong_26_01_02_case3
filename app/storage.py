"""A tiny thread-safe in-memory storage abstraction used by the app.

Provides a single `storage` instance with a small, well-documented API so the
rest of the code doesn't rely on module-level globals directly.
"""
from __future__ import annotations

import threading
from typing import Dict, List, Optional, Any


class Storage:
    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._users: Dict[str, Dict[str, Any]] = {}
        self._posts: List[Dict[str, Any]] = []

    def save_user(self, user_id: str, user_data: Dict[str, Any]) -> None:
        with self._lock:
            self._users[user_id] = dict(user_data)

    def get_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        with self._lock:
            v = self._users.get(user_id)
            return dict(v) if v is not None else None

    def save_post(self, post_id: int, post_data: Dict[str, Any]) -> None:
        with self._lock:
            self._posts.append(dict(post_data))

    def list_posts(self) -> List[Dict[str, Any]]:
        with self._lock:
            return [dict(p) for p in self._posts]

    def clear(self) -> None:
        """Clear all stored data (handy for tests)."""
        with self._lock:
            self._users.clear()
            self._posts.clear()


# Single shared instance used by the package
storage = Storage()
