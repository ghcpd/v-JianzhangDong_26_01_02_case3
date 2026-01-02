"""User management (secure, testable, small surface).

Technical improvements:
- Passwords are stored hashed (PBKDF2-HMAC) with per-user salt.
- Small validation on inputs.
- Persists to the package-level storage backend.
- Clear typing and docstrings to make testing straightforward.
"""
from __future__ import annotations

import hashlib
import hmac
import os
from typing import Dict, Optional

from app import storage

# Crypto parameters (reasonable defaults for demo/test)
_SALT_SIZE = 16
_PBKDF2_ITER = 100_000
_HASH_NAME = "sha256"

# In-memory cache (mirrors storage) for fast tests; storage is the source of truth.
users_db: Dict[str, Dict[str, str]] = {}  # username -> {"salt": hex, "hash": hex}


def _hash_password(password: str, salt: Optional[bytes] = None) -> Dict[str, str]:
    if salt is None:
        salt = os.urandom(_SALT_SIZE)
    dk = hashlib.pbkdf2_hmac(_HASH_NAME, password.encode("utf-8"), salt, _PBKDF2_ITER)
    return {"salt": salt.hex(), "hash": dk.hex()}


def _verify_password(password: str, salt_hex: str, hash_hex: str) -> bool:
    salt = bytes.fromhex(salt_hex)
    dk = hashlib.pbkdf2_hmac(_HASH_NAME, password.encode("utf-8"), salt, _PBKDF2_ITER)
    return hmac.compare_digest(dk.hex(), hash_hex)


def register_user(username: str, password: str) -> bool:
    """Register a user.

    Returns True on success, False when the username already exists or input invalid.
    """
    if not username or not password or len(username) > 150:
        return False
    # load authoritative store
    existing = storage.storage.get_user(username)
    if existing is not None:
        return False
    entry = _hash_password(password)
    users_db[username] = entry
    storage.storage.save_user(username, entry)
    return True


def login_user(username: str, password: str) -> bool:
    """Return True if credentials are valid, False otherwise."""
    entry = users_db.get(username) or storage.storage.get_user(username)
    if not entry:
        return False
    return _verify_password(password, entry["salt"], entry["hash"])
