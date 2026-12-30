# app/core/handlers.py
import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from app.core.exceptions import (
    InvalidCredentials,
    InvalidToken,
    TodoNotFound,
    UsernameTaken,
)

logger = logging.getLogger(__name__)


def register_handlers(app: FastAPI):
    @app.exception_handler(TodoNotFound)
    def todo_not_found(request: Request, exc: TodoNotFound):
        return JSONResponse(
            status_code=404,
            content={"detail": f"Todo {exc.todo_id} not found"},
        )

    @app.exception_handler(SQLAlchemyError)
    def database_error(request: Request, exc: SQLAlchemyError):
        logger.error("Database error", exc_info=exc)
        return JSONResponse(
            status_code=500,
            content={"detail": "Database error. Please try again later."},
        )

    @app.exception_handler(UsernameTaken)
    def username_taken(request: Request, exc: UsernameTaken):
        return JSONResponse(status_code=409, content={"detail": "Username already taken"})

    @app.exception_handler(InvalidCredentials)
    def invalid_credentials(request: Request, exc: InvalidCredentials):
        return JSONResponse(
            status_code=401,
            content={"detail": "Wrong username or password"},
            headers={"WWW-Authenticate": "Bearer"},
        )

    @app.exception_handler(InvalidToken)
    def invalid_token(request: Request, exc: InvalidToken):
        return JSONResponse(
            status_code=401,
            content={"detail": "Invalid or expired token"},
            headers={"WWW-Authenticate": "Bearer"},
        )