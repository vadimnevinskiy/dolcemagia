from collections.abc import Sequence
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import User
from dto import ResponseMessageDTO


async def get_users(db: AsyncSession) -> Sequence[User]:
    sql_query = select(User)
    result = await db.scalar(sql_query)

    return result


async def create_user(user: User, db: AsyncSession) -> User:
    db.add(user)
    await db.flush()

    return user


async def get_user(user_id: int, db: AsyncSession) -> User | None:
    sql_query = select(User).where(User.id == user_id)
    result: User = await db.scalar(sql_query)

    return result


async def get_user_by_email(email: str, db: AsyncSession) -> User | None:
    sql_query = select(User).where(User.email == email)
    result: User = await db.scalar(sql_query)

    return result


async def delete_user(user: User, db: AsyncSession) -> ResponseMessageDTO:
    await db.delete(user)
    await db.commit()

    return ResponseMessageDTO(status_code=200, message=f"Удалено {user.id}")


async def update_user(user: User, db: AsyncSession) -> User:
    await db.flush()
    await db.refresh(user)

    return user
