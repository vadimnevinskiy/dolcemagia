from pydantic import BaseModel
from datetime import datetime


class User(BaseModel):
    first_name: str
    last_name: str | None = None
    email: str


class UserCreate:
    password_hash: str


class UserResponse:
    id: int
    password_hash: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
