from typing import Optional
from sqlmodel import SQLModel

class UserCreate(SQLModel):
    username: str
    password: str

class UserRead(SQLModel):
    id: int
    username: str

class Token(SQLModel):
    access_token: str
    token_type: str

class TaskCreate(SQLModel):
    title: str
    completed: bool = False

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    completed: Optional[bool] = None

class TaskRead(SQLModel):
    id: int
    title: str
    completed: bool
    owner_id: int
