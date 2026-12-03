from collections.abc import Sequence
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from models import User
from repositories import users as crud_users
from schemas import UserCreate, UserUpdate
from errors import UserUndefined, UserAlreadyExists
from dto import ResponseMessageDTO


async def get_users(db: AsyncSession) -> Sequence[User]:
    response: Sequence[User] = await crud_users.get_users(db)

    return response


async def get_user_by_id(user_id: int, db: AsyncSession) -> User:
    user: User | None = await crud_users.get_user(user_id, db)

    if user is None:
        raise UserUndefined(user_id=user_id)

    return user


async def create_user(new_user: UserCreate, db: AsyncSession) -> User:
    existing_user: User = await crud_users.get_user_by_email(new_user.email, db)

    if existing_user is not None:
        raise UserAlreadyExists(email=new_user.email)

    user: User = User(
        first_name=new_user.first_name,
        last_name=new_user.last_name,
        email=new_user.email,
        password_hash=new_user.password_hash,
    )
    try:
        # В repositories делаем только flush()
        created_user: User = await crud_users.create_user(user, db)

        # Окончательно сохраняем изменения в базе
        await db.commit()
        await db.refresh(user)

    except IntegrityError as exc:
        # перехватим ошибку IntegrityError: это что-то, что нарушает правила, установленные для таблицы бд

        # Если два пользователя  одновременно сохраняют одинаковый email
        # прилетит ошибка IntegrityError уже на уровне flush(), без commit()
        # и из-за нарушения любых других ограничений.
        await db.rollback()  # откатим все изменения без сохранения

        constraint = getattr(exc.orig, "constraint_name", None)

        if constraint == "users_email_key":
            raise UserAlreadyExists(email=new_user.email) from exc

        raise  # Любая другая ошибка не относящаяся к email возникнет в исходном виде

    return created_user


async def delete_user(user_id: int, db: AsyncSession) -> ResponseMessageDTO:
    user: User = await crud_users.get_user(user_id, db)

    if user is None:
        raise UserUndefined(user_id)

    result: ResponseMessageDTO = await crud_users.delete_user(user, db)

    return result
