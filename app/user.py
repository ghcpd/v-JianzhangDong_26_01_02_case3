# user.py
from typing import Dict
import hashlib

users_db: Dict[str, str] = {}  # username -> hashed_password

def register_user(username: str, password: str) -> bool:
    if username in users_db:
        return False
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    users_db[username] = hashed_password
    return True

def login_user(username: str, password: str) -> bool:
    if username not in users_db:
        return False
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if users_db[username] != hashed_password:
        return False
    return True
