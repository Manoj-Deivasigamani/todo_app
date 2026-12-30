# app/services/todo_service.py
# Job: apply the rules (Chef)
from sqlalchemy.orm import Session

from app.core.exceptions import TodoNotFound
from app.models import Todo
from app.repositories import todo_repository
from app.schemas import TodoCreate, TodoPatch, TodoUpdate


def create_todo(db: Session, data: TodoCreate, user_id: int):
    todo = Todo(**data.model_dump(), user_id=user_id)
    return todo_repository.add(db, todo)


def list_todos(db: Session, user_id: int):
    return todo_repository.get_all(db, user_id)


def get_todo(db: Session, todo_id: int, user_id: int):
    todo = todo_repository.get_by_id(db, todo_id)
    # rule: the todo must exist and belong to this user
    if todo is None or todo.user_id != user_id:
        raise TodoNotFound(todo_id)
    return todo


def update_todo(db: Session, todo_id: int, data: TodoUpdate, user_id: int):
    todo = get_todo(db, todo_id, user_id)
    for field, value in data.model_dump().items():  # replace all fields
        setattr(todo, field, value)
    return todo_repository.save(db, todo)


def patch_todo(db: Session, todo_id: int, data: TodoPatch, user_id: int):
    todo = get_todo(db, todo_id, user_id)
    for field, value in data.model_dump(exclude_unset=True).items():  # only sent fields
        setattr(todo, field, value)
    return todo_repository.save(db, todo)


def delete_todo(db: Session, todo_id: int, user_id: int):
    todo = get_todo(db, todo_id, user_id)
    todo_repository.delete(db, todo)