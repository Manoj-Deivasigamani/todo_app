# app/repositories/todo_repository.py
# Job: database work only (Storekeeper)
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Todo


def add(db: Session, todo: Todo):
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


def get_all(db: Session, user_id: int):
    query = select(Todo).where(Todo.user_id == user_id).order_by(Todo.id)
    return db.scalars(query).all()


def get_by_id(db: Session, todo_id: int):
    return db.get(Todo, todo_id)  # None if not found


def save(db: Session, todo: Todo):
    db.commit()
    db.refresh(todo)
    return todo


def delete(db: Session, todo: Todo):
    db.delete(todo)
    db.commit()