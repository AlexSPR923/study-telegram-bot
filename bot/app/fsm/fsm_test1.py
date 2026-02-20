from aiogram import Router
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.filters import Command, CommandStart

router = Router()


class RegTest1(StatesGroup):
    first_name = State()
    second_name = State()
    city = State()
   
@router.message(Command('regtask1'))
async def start_reg(message: Message, state: FSMContext):
    await state.set_state(RegTest1.first_name)
    await message.answer('Тест1: Введите своё имя')

@router.message(RegTest1.first_name)
async def step1(message: Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await state.set_state(RegTest1.second_name)
    await message.answer('Тест1: Введите свою фамилию')

@router.message(RegTest1.second_name)
async def step2(message: Message, state: FSMContext):
    await state.update_data(second_name=message.text)
    await state.set_state(RegTest1.city)
    await message.answer('Тест1: Введите свой город')

@router.message(RegTest1.city)
async def end_reg(message: Message, state: FSMContext):
    await state.update_data(city=message.text)
    data = await state.get_data()

    frstn = data['first_name']
    scn = data['second_name']
    city = data['city']

    msg_text = f'Тест1: Регистрация завершена \n{frstn} \n{scn} \n{city}'
    await message.answer(msg_text)
    await state.clear()



