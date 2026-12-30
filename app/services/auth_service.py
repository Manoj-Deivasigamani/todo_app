from sqlalchemy.orm import Session

from app.core.exceptions import UsernameTaken,InvalidCredentials
from app.core.security import hash_password,create_access_token,verify_password
from app.models import User
from app.repositories import user_repository
from app.schemas import UserCreate


def register(db: Session, data: UserCreate):
    if user_repository.get_by_username(db, data.username):
        raise UsernameTaken()
    user = User(username=data.username, hashed_password=hash_password(data.password))
    return user_repository.add(db, user)

def login(db: Session, username: str, password: str):
    user = user_repository.get_by_username(db, username)
    if user is None or not verify_password(password, user.hashed_password):
        raise InvalidCredentials()
    return {"access_token": create_access_token(user.username), "token_type": "bearer"}