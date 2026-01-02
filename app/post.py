# post.py
from typing import List, Dict
from .storage import save_post, get_all_posts


def create_post(title: str, content: str, user_role: str) -> Dict[str, str]:
    """Create a post if the user has admin privileges."""
    if user_role != 'ADMIN':
        raise PermissionError('permission denied')
    post = {"title": title, "content": content}
    save_post(post)
    return post


def list_posts() -> List[Dict[str, str]]:
    return get_all_posts()
