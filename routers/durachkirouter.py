from telethon import TelegramClient, events
from aiogram import Dispatcher, Router, Bot, F
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, ReplyParameters, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

lolrouter = Router()

@lolrouter.message(Command('kutaki'))
async def parsing(message: Message):
    kb_list = [
        [InlineKeyboardButton(text='Арсен кутак', callback_data='Арсен Кутак')],
        [InlineKeyboardButton(text='Ахмет кутак', callback_data='Ахмет Кутак')],
        [InlineKeyboardButton(text='Егор кутак', callback_data='Егор Кутак')],
        [InlineKeyboardButton(text='Саян кутак', callback_data='Саян Кутак')]
    ]
    await message.answer('Кто кутак?', reply_markup=InlineKeyboardMarkup(inline_keyboard=kb_list))
    

@lolrouter.callback_query(F.data.in_(['Арсен Кутак', 'Ахмет Кутак', 'Егор Кутак', 'Саян Кутак']))
async def process_callback(callback: CallbackQuery):
    await callback.message.answer(callback.data)
    await callback.answer()
    

