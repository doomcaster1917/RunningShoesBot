from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
import models
from tools import data_to_xls_converter
left_users_router = Router()


@left_users_router.message(Command("Отписавшиеся"))
async def echo(message: Message, db: AsyncSession) -> None:
    result = await (db.execute(select(models.LeftUser)))
    left_users = result.scalars().all()

    file = await data_to_xls_converter(left_users=left_users)
    quantity = len(left_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )

@left_users_router.message(Command("Отписавшиеся-неделя"))
async def echo(message: Message, db: AsyncSession) -> None:
    week_ago = datetime.now() - timedelta(days=7)
    result = await (db.execute(select(models.LeftUser).where(models.LeftUser.date_left > week_ago)))
    left_users = result.scalars().all()

    file = await data_to_xls_converter(left_users=left_users)
    quantity = len(left_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )

@left_users_router.message(Command("Отписавшиеся-месяц"))
async def echo(message: Message, db: AsyncSession) -> None:
    week_ago = datetime.now() - timedelta(days=30)
    result = await (db.execute(select(models.LeftUser).where(models.LeftUser.date_left > week_ago)))
    left_users = result.scalars().all()

    file = await data_to_xls_converter(left_users=left_users)
    quantity = len(left_users)
    await message.answer_document(
        document=file,
        caption=f"Всего {quantity} пользователей"
    )