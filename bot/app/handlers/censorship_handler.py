from aiogram.types import Message
from aiogram import F, Router
from aiogram.types import Message

router = Router()

@router.message(F.text.lower().contains('блять') | 
                F.text.lower().contains('хуй') | 
                F.text.lower().contains('ебать'))
async def censure(msg: Message):
    await msg.answer('Не ругайся тут блять!')

@router.message()
async def echo(msg: Message):
    await msg.answer('Технические работы')

