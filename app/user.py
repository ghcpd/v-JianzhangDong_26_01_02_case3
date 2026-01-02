# user.py
from typing import Dict, TypedDict, Optional
import hashlib
import secrets

class _StoredCreds(TypedDict):
    salt: str
    hash: str

users_db: Dict[str, _StoredCreds] = {}  # username -> credentials


def _hash_password(password: str, salt: Optional[str] = None) -> _StoredCreds:
    """Return a dict with a salt and a PBKDF2-HMAC-SHA256 hash hexadecimal string."""
    if salt is None:
        salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return {"salt": salt, "hash": dk.hex()}


def register_user(username: str, password: str) -> bool:
    """Register a user with a salted hash password.

    Raises ValueError for invalid inputs.
    Returns True when created, False if user already exists.
    """
    if not username or not password or len(password) < 8:
        raise ValueError('username and password required; password must be >=8 chars')
    if username in users_db:
        return False
    users_db[username] = _hash_password(password)
    return True


def verify_password(username: str, password: str) -> bool:
    creds = users_db.get(username)
    if creds is None:
        return False
    return _hash_password(password, salt=creds['salt'])['hash'] == creds['hash']


def login_user(username: str, password: str) -> bool:
    """Return True if username/password verify, False otherwise."""
    return verify_password(username, password)
