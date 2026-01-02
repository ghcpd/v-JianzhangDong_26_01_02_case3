# user.py
"""User management with simple password hashing (in-memory).

This module improves on the previous plaintext storage by using a
salted PBKDF2-HMAC password hash and clearer validation behavior.
"""
from typing import Dict, Optional, Tuple
import hashlib
import os
import secrets

users_db: Dict[str, str] = {}  # username -> "salt$hash" (hex)

# constants for PBKDF2
_ITERATIONS = 100_000
_HASH_NAME = "sha256"
_SALT_BYTES = 16


def _hash_password(password: str, salt: Optional[bytes] = None) -> Tuple[bytes, bytes]:
    """Return (salt, hash) for the given password."""
    if salt is None:
        salt = os.urandom(_SALT_BYTES)
    pwd_hash = hashlib.pbkdf2_hmac(_HASH_NAME, password.encode("utf-8"), salt, _ITERATIONS)
    return salt, pwd_hash


def _encode_storage(salt: bytes, pwd_hash: bytes) -> str:
    return salt.hex() + "$" + pwd_hash.hex()


def _decode_storage(stored: str) -> Tuple[bytes, bytes]:
    salt_hex, hash_hex = stored.split("$")
    return bytes.fromhex(salt_hex), bytes.fromhex(hash_hex)


def register_user(username: str, password: str) -> bool:
    """Register a new user.

    - returns True on success, False if user already exists.
    - raises ValueError for invalid inputs (empty username or short password).
    """
    if not username or not username.strip():
        raise ValueError("username must be non-empty")
    if not password or len(password) < 8:
        raise ValueError("password must be at least 8 characters")
    if username in users_db:
        return False
    salt, pwd_hash = _hash_password(password)
    users_db[username] = _encode_storage(salt, pwd_hash)
    return True


def login_user(username: str, password: str) -> bool:
    """Verify credentials; returns True when credentials match."""
    stored = users_db.get(username)
    if not stored:
        return False
    salt, expected_hash = _decode_storage(stored)
    _, pwd_hash = _hash_password(password, salt)
    return secrets.compare_digest(pwd_hash, expected_hash)


# helper for tests/debugging
def _get_stored_value(username: str) -> Optional[str]:
    return users_db.get(username)

