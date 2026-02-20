from aiogram.types import ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

menu = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Меню')]], resize_keyboard=True)

options = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Добавить пользователя', callback_data='add_user')],
    [InlineKeyboardButton(text='Обновить данные пользователя', callback_data='update_user')],
    [InlineKeyboardButton(text='Удалить пользователя', callback_data='delete_user')]
])

