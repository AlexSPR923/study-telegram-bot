from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message

router = Router()

class RegTest2(StatesGroup):
    name = State()
    surname = State()
    house_number = State()

@router.message(Command('regtask2'))
async def start_reg(msg: Message, state: FSMContext):
    await state.set_state(RegTest2.name)
    await msg.answer('Введи своё имя')

@router.message(RegTest2.name)
async def step1(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await state.set_state(RegTest2.surname)
    await msg.answer('Введите свою фамилию')

@router.message(RegTest2.surname)
async def step2(msg: Message, state: FSMContext):
    await state.update_data(surname=msg.text)
    await state.set_state(RegTest2.house_number)
    await msg.answer('Введите номер своего дома')

@router.message(RegTest2.house_number)
async def end_reg(msg: Message, state: FSMContext):
    await state.update_data(house_number=msg.text)
    data = await state.get_data()
    await state.clear()
    answer_text = f'Поздравляем! Регистрация прошла успешно. \n{data['name']} \n{data['surname']} \n{data['house_number']}'
    await msg.answer(answer_text)
