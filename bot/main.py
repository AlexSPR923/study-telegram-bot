import asyncio
import logging

from dotenv import load_dotenv
import os

from aiogram import Bot, Dispatcher
from config import TOKEN
from app.handlers.handlers import router as r1
from app.fsm.fsm_test1 import router as r2
from app.fsm.fsm_test2 import router as r3
from app.handlers.user_handler import router as r4
from app.handlers.censorship_handler import router as r5


load_dotenv()

# 2. Получаем токен по его имени (ключу) из .env
# Если токена нет, getenv вернет None
TOKEN = os.getenv("BOT_TOKEN")


bot = Bot(token=TOKEN)
dp = Dispatcher()

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    dp.include_routers(r1, r2, r3, r4, r5)
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')


