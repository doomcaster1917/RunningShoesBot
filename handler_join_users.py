from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
import models
from tools import data_to_xls_converter

joined_users_router = Router()


@joined_users_router.message(Command("Грязные_подписчики"))
async def echo(message: Message, db: AsyncSession) -> None:

    # Запрос: пользователи, подписавшиеся за неделю и не покинувшие канал
    result = await db.execute(
        select(models.User)
    )

    came_users = result.scalars().all()
    file = await data_to_xls_converter(came_users=came_users)
    quantity = len(came_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )

@joined_users_router.message(Command("Грязные_подписчики_неделя"))
async def echo(message: Message, db: AsyncSession) -> None:
    week_ago = datetime.now() - timedelta(days=7)

    # Запрос: пользователи, подписавшиеся за неделю и не покинувшие канал
    result = await db.execute(
        select(models.User)
        .where(models.User.date_join > week_ago)
    )

    came_users = result.scalars().all()
    file = await data_to_xls_converter(came_users=came_users)
    quantity = len(came_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )



@joined_users_router.message(Command("Грязные_подписчики_месяц"))
async def echo(message: Message, db: AsyncSession) -> None:
    week_ago = datetime.now() - timedelta(days=30)

    # Запрос: пользователи, подписавшиеся за неделю и не покинувшие канал
    result = await db.execute(
        select(models.User)
        .where(models.User.date_join > week_ago)
    )

    came_users = result.scalars().all()
    file = await data_to_xls_converter(came_users=came_users)
    quantity = len(came_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )