from aiogram import Bot, Dispatcher
import asyncio
from config import BOT_TOKEN
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from database import SessionLocal
from router import router
from handler_join_users import joined_users_router
from handlers_left_users import left_users_router
from handlers_clear_join_users import joined_users_clear_router
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

# Middleware для управления сессиями базы данных
class DbSessionMiddleware:
    async def __call__(self, handler, event, data):
        async with SessionLocal() as db:
            data["db"] = db  # Передаём сессию в данные обработчика
            return await handler(event, data)

@dp.message(Command('start'))
async def echo(message: Message) -> None:
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="/Чистые_подписчики"), KeyboardButton(text="/Чистые_подписчики_неделя"), KeyboardButton(text="/Чистые_подписчики_месяц")],
            [KeyboardButton(text="/Грязные_подписчики"), KeyboardButton(text="/Грязные_подписчики_неделя"), KeyboardButton(text="/Грязные_подписчики_месяц")],
            [KeyboardButton(text="/Отписавшиеся"), KeyboardButton(text="/Отписавшиеся-неделя"), KeyboardButton(text="/Отписавшиеся-месяц")]
        ],
        resize_keyboard=True,  # Автоматически подстраивает размер кнопок
        one_time_keyboard=False  # Клавиатура остаётся видимой после использования
    )

    await message.answer("Система управления полётами", reply_markup=keyboard)

dp.update.middleware(DbSessionMiddleware())

async def main():
    dp.include_routers(router, joined_users_router, left_users_router, joined_users_clear_router)
    await dp.start_polling(bot, allowed_updates=["message", "inline_query", "chat_member"])


if __name__ == "__main__":
    asyncio.run(main())