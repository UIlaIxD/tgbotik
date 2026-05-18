import asyncio
from aiogram import Dispatcher, Router, Bot, F
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, ReplyParameters, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

helprouter = Router()

kb_main = [[InlineKeyboardButton(text='🛠Команды', callback_data='comands')], [InlineKeyboardButton(text='🤹‍♂Стикеры', callback_data='stickers')]]
kb_stiks = [[InlineKeyboardButton(text='😧Окаки', callback_data='okaki')], [InlineKeyboardButton(text='☠остальное', callback_data='others')]]
back = [[InlineKeyboardButton(text='⬅️Назад', callback_data='back')]]

@helprouter.message(Command('uhelp'))
async def help(message: Message):
    await message.answer("Выберите:", reply_markup=InlineKeyboardMarkup(inline_keyboard=kb_main))

@helprouter.callback_query(F.data == 'comands')
async def send_like(callback: CallbackQuery):
    await callback.message.edit_text("/ustart\n/uhelp\n/idea\n\nИгровые:\nНастройка режимов игры\n/gamemode\nУзнать счёт /score\n/leaderboard\n\n/777\n/footbik\n/basket\n/kosti\n/bowling\n/dart", reply_markup=InlineKeyboardMarkup(inline_keyboard=back))
    await callback.answer()

@helprouter.callback_query(F.data == 'stickers')
async def stiks(callback: CallbackQuery):
    await callback.message.edit_text("Выберите стикеры:", reply_markup=InlineKeyboardMarkup(inline_keyboard=kb_stiks + back))
    await callback.answer()

@helprouter.callback_query(F.data == 'okaki')
async def okaki(callback: CallbackQuery):
    await callback.message.edit_text("Бот реагинирует на:\nокак, это как, итак, как-то так, вон оно как, огадэм, а чё так, кутак, какао, эвоно как, как так то, но как, вот так", reply_markup=InlineKeyboardMarkup(inline_keyboard=back))
    await callback.answer()

@helprouter.callback_query(F.data == 'others')
async def others(callback: CallbackQuery):
    await callback.message.edit_text("Бот реагирует на:\nчего, бля/похуй, ля ля, понял/спасибо, алё", reply_markup=InlineKeyboardMarkup(inline_keyboard=back))
    await callback.answer()

@helprouter.callback_query(F.data == 'back')
async def goback(callback: CallbackQuery):
    await callback.message.edit_text("Выберите:", reply_markup=InlineKeyboardMarkup(inline_keyboard=kb_main))
    await callback.answer()

