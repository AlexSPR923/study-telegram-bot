from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from app.keyboards import reply_keyboards as kb
from app.db import tgdb as db

router = Router()

class BotUser(StatesGroup):
    user_id = State()
    username = State()
    first_name = State()
    second_name = State()
    city = State()

@router.callback_query(F.data == 'add_user')
async def add_user(callback: CallbackQuery, state: FSMContext):
    await state.set_state(BotUser.user_id)
    await state.update_data(user_id=callback.from_user.id)
    await state.set_state(BotUser.username)
    await state.update_data(username=callback.from_user.username)
    await state.set_state(BotUser.first_name)
    await callback.message.answer('Введите своё имя')

@router.message(BotUser.first_name)
async def set_first_name(msg: Message, state: FSMContext):
    await state.update_data(first_name=msg.text)
    await state.set_state(BotUser.second_name)
    await msg.answer('Введите свою фамилию')

@router.message(BotUser.second_name)
async def set_second_name(msg: Message, state: FSMContext):
    await state.update_data(second_name=msg.text)
    await state.set_state(BotUser.city)
    await msg.answer('Введите свой город')

@router.message(BotUser.city)
async def add_new_user(msg: Message, state: FSMContext):
    await state.update_data(city=msg.text)
    data = await state.get_data()
    await db.add_user(data['user_id'], data['username'], data['first_name'], data['second_name'], data['city'])
    await state.clear()
    await msg.answer('Пользователь успешно добавлен')



    