from typing import Dict, List, Any
import threading

_lock = threading.Lock()
_data_store: Dict[str, Any] = {
    'users': {},
    'posts': []
}


def save_user(user_id: str, user_data: Dict) -> None:
    with _lock:
        _data_store['users'][user_id] = user_data


def save_post(post: Dict) -> None:
    with _lock:
        _data_store['posts'].append(post)


def get_all_posts() -> List[Dict]:
    with _lock:
        return list(_data_store['posts'])
