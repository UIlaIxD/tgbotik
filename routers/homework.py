from telethon import TelegramClient, events
from aiogram import Dispatcher, Router, Bot, F
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, ReplyParameters, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

hwrouter = Router()


rusn = InlineKeyboardButton(text='❌Русский', callback_data='rusn')
rusy = InlineKeyboardButton(text='✅Русский', callback_data='rusy')
litran = InlineKeyboardButton(text='❌Литра', callback_data='litran')
litray = InlineKeyboardButton(text='✅Литра', callback_data='litray')
himyan = InlineKeyboardButton(text='❌Химия', callback_data='himyan')
himyay = InlineKeyboardButton(text='✅Химия', callback_data='himyay')
bion = InlineKeyboardButton(text='❌Биология', callback_data='bion')
bioy = InlineKeyboardButton(text='✅Биология', callback_data='bioy')
mathn = InlineKeyboardButton(text='❌Математика', callback_data='mathn')
mathy = InlineKeyboardButton(text='✅Математика', callback_data='mathy')
informatn = InlineKeyboardButton(text='❌Информатика', callback_data='informatn')
informaty = InlineKeyboardButton(text='✅Информатика', callback_data='informaty')
historyn = InlineKeyboardButton(text='❌История', callback_data='historyn')
historyy = InlineKeyboardButton(text='✅История', callback_data='historyy')
obshestvon = InlineKeyboardButton(text='❌Общество', callback_data='obshestvon')
obshestvoy = InlineKeyboardButton(text='✅Общество', callback_data='obshestvoy')
physicsn = InlineKeyboardButton(text='❌Физика', callback_data='physicsn')
physicsy = InlineKeyboardButton(text='✅Физика', callback_data='physicsy')
OBZRn = InlineKeyboardButton(text='❌ОБЗР', callback_data='OBZRn')
OBZRy = InlineKeyboardButton(text='✅ОБЗР', callback_data='OBZRy')
geogrn = InlineKeyboardButton(text='❌География', callback_data='geogrn')
geogry = InlineKeyboardButton(text='✅География', callback_data='geogry')
englishn = InlineKeyboardButton(text='❌Английский', callback_data='englishn')
englishy = InlineKeyboardButton(text='✅Английский', callback_data='englishy')
VVSn = InlineKeyboardButton(text='❌ВВС', callback_data='VVSn')
VVSy = InlineKeyboardButton(text='✅ВВС', callback_data='VVSy')
OPDn = InlineKeyboardButton(text='❌ОПД', callback_data='OPDn')
OPDy = InlineKeyboardButton(text='✅ОПД', callback_data='OPDy')
Find = InlineKeyboardButton(text='НАЙТИ', callback_data='Find')

startkb_list = [rusn, litran, himyan, bion, mathn, informatn, historyn, obshestvon, physicsn, OBZRn, geogrn, englishn, VVSn, OPDn]

def kb(getkb = startkb_list):
    #print(getkb)
    kb_list = []
    row = []
    for _ in range(8):
        if len(row) != 0:
            kb_list.append(row)
        row = []
        for _ in range(2):
            if len(getkb) != 0:
                row.append(getkb[0])
                getkb.pop(0)
    kb_list.append([Find])
    return kb_list

@hwrouter.message(Command('hw'))
async def parsing(message: Message):
    kb_list = kb()
    #print(kb_list)
    await message.answer('Выберите Предметы:', reply_markup=InlineKeyboardMarkup(inline_keyboard=kb_list))
    


