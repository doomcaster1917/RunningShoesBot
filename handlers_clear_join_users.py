from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
import models
from sqlalchemy.sql import not_
from tools import data_to_xls_converter

joined_users_clear_router = Router()


@joined_users_clear_router.message(Command("Чистые_подписчики"))
async def echo(message: Message, db: AsyncSession) -> None:
    result = await db.execute(
        select(models.User)
        .where(not_(models.User.user_id.in_(select(models.LeftUser.user_id)))
               )
    )

    came_users = result.scalars().all()
    file = await data_to_xls_converter(came_users=came_users)
    quantity = len(came_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )

@joined_users_clear_router.message(Command("Чистые_подписчики_неделя"))
async def echo(message: Message, db: AsyncSession) -> None:
    week_ago = datetime.now() - timedelta(days=7)

    # Запрос: пользователи, подписавшиеся за неделю и не покинувшие канал
    result = await db.execute(
        select(models.User)
        .where(
            (models.User.date_join > week_ago) &  # Подписались за последнюю неделю
            not_(models.User.user_id.in_(select(models.LeftUser.user_id)))  # Не в leftusers
        )
    )

    came_users = result.scalars().all()
    file = await data_to_xls_converter(came_users=came_users)
    quantity = len(came_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )


@joined_users_clear_router.message(Command("Чистые_подписчики_месяц"))
async def echo(message: Message, db: AsyncSession) -> None:
    week_ago = datetime.now() - timedelta(days=30)

    # Запрос: пользователи, подписавшиеся за неделю и не покинувшие канал
    result = await db.execute(
        select(models.User)
        .where(
            (models.User.date_join > week_ago) &  # Подписались за последнюю неделю
            not_(models.User.user_id.in_(select(models.LeftUser.user_id)))  # Не в leftusers
        )
    )

    came_users = result.scalars().all()
    file = await data_to_xls_converter(came_users=came_users)
    quantity = len(came_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )