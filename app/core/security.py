# app/core/security.py
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from app.core.config import SECRET_KEY

password_hash = PasswordHash.recommended()


def hash_password(password: str):
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str):
    return password_hash.verify(password, hashed_password)


def create_access_token(username: str):
    expires = datetime.now(timezone.utc) + timedelta(minutes=30)
    data = {"sub": username, "exp": expires}
    return jwt.encode(data, SECRET_KEY, algorithm="HS256")