# post.py
import json
import os
from typing import List, Dict, Any

POSTS_FILE = "posts.json"

def _load_posts() -> List[Dict[str, Any]]:
    if os.path.exists(POSTS_FILE):
        with open(POSTS_FILE, "r") as f:
            return json.load(f)
    return []

def _save_posts(posts: List[Dict[str, Any]]):
    with open(POSTS_FILE, "w") as f:
        json.dump(posts, f)

posts: List[Dict[str, Any]] = _load_posts()

def create_post(title: str, content: str, user_role: str) -> str:
    if user_role != "ADMIN":
        return "Permission denied"
    posts.append({"title": title, "content": content})
    _save_posts(posts)
    return "Post created"

def list_posts() -> List[Dict[str, Any]]:
    return posts
