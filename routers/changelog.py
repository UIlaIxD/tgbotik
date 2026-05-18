import asyncio
from aiogram import Dispatcher, Router, Bot, F
from aiogram.filters import Command
from aiogram.types import Message, Sticker, ReplyParameters, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.exceptions import TelegramBadRequest

logrouter = Router()

async def v1_0_0(message: Message):
    try:
        await message.edit_text("v1.0.0 • 11.05.2026\n\n• ОФФИЦИАЛЬНО БОТ БОЛЬШЕ НЕ TestMyUlik, А ПРОСТО MyUlik!\n• добавлены комманды !gamemode,\n!score, !leaderboard итд\n• создана база данных для хранения очков пользователей\n• Много че добавлено короче прям ваще капец изучайте /uhelp", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='<', callback_data='0.10.0'), InlineKeyboardButton(text='1.0.0', callback_data=' ')]]))
    except TelegramBadRequest:
        await message.answer("v1.0.0 • 11.05.2026\n\n• ОФФИЦИАЛЬНО БОТ БОЛЬШЕ НЕ TestMyUlik, А ПРОСТО MyUlik!\n• добавлены комманды !gamemode,\n!score, !leaderboard итд\n• создана база данных для хранения очков пользователей\n• Много че добавлено короче прям ваще капец изучайте /uhelp", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='<', callback_data='0.10.0'), InlineKeyboardButton(text='1.0.0', callback_data=' ')]]))

async def v0_10_0(message: Message):
    await message.edit_text("v0.10.0 • 23.04.2026\n\n• добавлен Throttling Middleware для борьбы со спамом", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='<', callback_data='0.9.0'), InlineKeyboardButton(text='0.10.0', callback_data=' '), InlineKeyboardButton(text='>', callback_data='1.0.0')]]))

async def v0_9_0(message: Message):
    await message.edit_text("v0.9.0 • 15.04.2026\n\n• добавлена комманда !changes с историями изменений\n• изменено приветствие !ustart", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='<', callback_data='0.8.0'), InlineKeyboardButton(text='0.9.0', callback_data=' '), InlineKeyboardButton(text='>', callback_data='0.10.0')]]))

async def v0_8_0(message: Message):
    await message.edit_text("v0.8.0 • 15.04.2026\n\n• добавлена комманда !idea и предложка", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='<', callback_data='0.7.0'), InlineKeyboardButton(text='0.8.0', callback_data=' '), InlineKeyboardButton(text='>', callback_data='0.9.0')]]))

async def v0_7_0(message: Message):
    await message.edit_text("v0.7.0 • 13.04.2026\n\n• исправлены мелкие ошибки\n• улучшена комманда !help", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='<', callback_data='0.6.0'), InlineKeyboardButton(text='0.7.0', callback_data=' '), InlineKeyboardButton(text='>', callback_data='0.8.0')]]))

async def v0_6_0(message: Message):
    await message.edit_text("v0.6.0\n\n• добавлена комманда !ai, использующая gpt-4o-mini", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='<', callback_data='0.5.0'), InlineKeyboardButton(text='0.6.0', callback_data=' '), InlineKeyboardButton(text='>', callback_data='0.7.0')]]))

async def v0_5_0(message: Message):
    await message.edit_text("• v0.5.0 и ранее список изменений утерян", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='0.5.0', callback_data=' '), InlineKeyboardButton(text='>', callback_data='0.6.0')]]))

@logrouter.message(Command('changes'))
async def lastv(message: Message):
    # ! ! ! ! ! ! ! ! ! !
    # Don't forget change last functions'' methods 
    # ! ! ! ! ! ! ! ! ! !
    await v1_0_0(message)

@logrouter.callback_query(F.data == '1.0.0')
async def editto1(callback: CallbackQuery):
    await v1_0_0(callback.message)
    await callback.answer()

@logrouter.callback_query(F.data == '0.10.0')
async def editto0_10(callback: CallbackQuery):
    await v0_10_0(callback.message)
    await callback.answer()

@logrouter.callback_query(F.data == '0.9.0')
async def editto0_9(callback: CallbackQuery):
    await v0_9_0(callback.message)
    await callback.answer()

@logrouter.callback_query(F.data == '0.8.0')
async def editto0_8(callback: CallbackQuery):
    await v0_8_0(callback.message)
    await callback.answer()

@logrouter.callback_query(F.data == '0.7.0')
async def editto0_7(callback: CallbackQuery):
    await v0_7_0(callback.message)
    await callback.answer()

@logrouter.callback_query(F.data == '0.6.0')
async def editto0_6(callback: CallbackQuery):
    await v0_6_0(callback.message)
    await callback.answer()

@logrouter.callback_query(F.data == '0.5.0')
async def editto0_5(callback: CallbackQuery):
    await v0_5_0(callback.message)
    await callback.answer()

