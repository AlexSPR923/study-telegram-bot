
from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from app.keyboards import reply_keyboards as kb




router = Router()

class Reg(StatesGroup):
    first_name = State()
    second_name = State()
    phone_number = State()
    email = State()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.reply('Здоровых ебут, а нас приветствуют', 
                        reply_markup=kb.options)


@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer('Нет')


@router.message(F.text == 'Иди нахуй!')
async def sam_idi_nahui(message: Message):
    await message.answer('Сам иди нахуй!')

@router.message(F.photo)
async def photo_handler(message: Message):
    await message.answer(f'ID photo: {message.photo[-1].file_id}')
    await message.answer('Ну ты и урод ебаный')
    await message.answer_photo(photo='https://spbcult.ru/news/anonsy/vkontakte-obyavila-samye-populyarnye-memy-goda/')


@router.callback_query(F.data == 'test_callback')
async def test_callback_cmd(callback: CallbackQuery):
    await callback.answer('Вы выбрали опцию')
    await callback.message.edit_text('Дратути')



@router.message(Command('reg'))
async def reg_step1(message: Message, state: FSMContext):
    await state.set_state(Reg.first_name)
    await message.answer('Введите ваше имя')


@router.message(Reg.first_name)
async def reg_step2(message: Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await state.set_state(Reg.second_name)
    await message.answer('Введите фамилию')

@router.message(Reg.second_name)
async def reg_step3(message: Message, state: FSMContext):
    await state.update_data(second_name=message.text)
    await state.set_state(Reg.phone_number)
    await message.answer('Введите номер телефона')

@router.message(Reg.phone_number)
async def reg_step4(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    await state.set_state(Reg.email)
    await message.answer('Введите свой email')

@router.message(Reg.email)
async def reg_step5(message: Message, state: FSMContext):
    await state.update_data(email=message.text)
    data = await state.get_data()
    await message.answer(f'Спасибо регистрация завершена! \n Имя: {data['first_name']} \n Фамилия: {data['second_name']} \n Номер телефона: {data['phone_number']} \n Email: {data['email']}')
    await state.clear()















