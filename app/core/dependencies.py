# app/core/dependencies.py
import jwt
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.config import SECRET_KEY
from app.core.exceptions import InvalidToken
from app.database import get_db
from app.repositories import user_repository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise InvalidToken()
    user = user_repository.get_by_username(db, data.get("sub"))
    if user is None:
        raise InvalidToken()
    return user