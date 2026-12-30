from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import User


def get_by_username(db: Session, username: str):
    return db.scalars(select(User).where(User.username == username)).first()


def add(db: Session, user: User):
    db.add(user)
    db.commit()
    db.refresh(user)
    return user