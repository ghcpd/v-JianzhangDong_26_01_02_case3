# user.py
import hashlib
import json
import os
from typing import Dict

USERS_FILE = "users.json"

def _load_users() -> Dict[str, str]:
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return {}

def _save_users(users: Dict[str, str]):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

users_db: Dict[str, str] = _load_users()

def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username: str, password: str) -> bool:
    if username in users_db:
        return False
    users_db[username] = _hash_password(password)
    _save_users(users_db)
    return True

def login_user(username: str, password: str) -> bool:
    if username not in users_db:
        return False
    if users_db[username] != _hash_password(password):
        return False
    return True
