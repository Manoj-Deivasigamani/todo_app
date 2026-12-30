# app/main.py
from fastapi import FastAPI

from app.core.handlers import register_handlers
from app.database import Base, engine
from app.models import Todo  # registers the table with Base
from app.routers import auth, todos

Base.metadata.create_all(bind=engine)  # creates missing tables

app = FastAPI(title="Todo App")
app.include_router(todos.router)
app.include_router(auth.router)
register_handlers(app)