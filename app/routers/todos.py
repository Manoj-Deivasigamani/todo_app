# app/routers/todos.py
# Job: take the request, send the reply (Waiter)
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database import get_db
from app.models import User
from app.schemas import TodoCreate, TodoPatch, TodoResponse, TodoUpdate
from app.services import todo_service

router = APIRouter(prefix="/api/todos", tags=["Todos"])


@router.post("", response_model=TodoResponse, status_code=201)
def create_todo(
    data: TodoCreate, db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return todo_service.create_todo(db, data, user.id)


@router.get("", response_model=list[TodoResponse])
def list_todos(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return todo_service.list_todos(db, user.id)


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(
    todo_id: int, db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return todo_service.get_todo(db, todo_id, user.id)


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int, data: TodoUpdate, db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return todo_service.update_todo(db, todo_id, data, user.id)


@router.patch("/{todo_id}", response_model=TodoResponse)
def patch_todo(
    todo_id: int, data: TodoPatch, db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return todo_service.patch_todo(db, todo_id, data, user.id)


@router.delete("/{todo_id}", status_code=204)
def delete_todo(
    todo_id: int, db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    todo_service.delete_todo(db, todo_id, user.id)