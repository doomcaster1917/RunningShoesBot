from aiogram.filters import ChatMemberUpdatedFilter, JOIN_TRANSITION, LEAVE_TRANSITION
from aiogram.types import ChatMemberUpdated
from aiogram import Router
import models
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

router = Router()

@router.chat_member(ChatMemberUpdatedFilter(JOIN_TRANSITION))
async def user_joined_channel(update: ChatMemberUpdated, db: AsyncSession):
    stmt = insert(models.User).values(
        user_id=update.from_user.id,
        username=update.from_user.username,
        full_name=update.from_user.full_name
    ).on_conflict_do_nothing(
        index_elements=["user_id"]
    )
    await db.execute(stmt)
    await db.commit()



@router.chat_member(ChatMemberUpdatedFilter(LEAVE_TRANSITION))
async def user_left_channel(update: ChatMemberUpdated, db: AsyncSession):
    stmt = insert(models.LeftUser).values(
        user_id=update.from_user.id,
    ).on_conflict_do_nothing(
        index_elements=["user_id"]
    )
    await db.execute(stmt)
    await db.commit()
