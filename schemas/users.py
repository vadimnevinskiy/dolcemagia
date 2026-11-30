from pydantic import BaseModel
from datetime import datetime


class User(BaseModel):
    first_name: str
    last_name: str | None = None
    email: str


class UserCreate(User):
    password_hash: str


class UserUpdate(User):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    password_hash: str | None = None


class UserResponse(User):
    id: int
    password_hash: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
