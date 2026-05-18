import logging
import os
import sys
import time
import asyncio
from pathlib import Path
from aiogram import Dispatcher, Bot, F, types
from aiogram.types.dice import DiceEmoji
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, CallbackQuery
from dotenv import load_dotenv
from routers.dices import dicesrouter
from routers.okaki import okakirouter
from routers.stik import stikrouter
from routers.homework import hwrouter
from routers.durachkirouter import lolrouter
#from routers.ai import airouter
from routers.help import helprouter
from routers.predlozhka import idearouter
from routers.changelog import logrouter
from routers.throttling import ThrottlingMiddleware, CheckUserMiddleware
from db.gamedb import init_db, register_user, get_all_users

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

sys.path.insert(0, str(Path(__file__).parent.parent))
load_dotenv()
bot = Bot(os.getenv('TOKEN'))
api_id = os.getenv('api_id')
api_hash = os.getenv('api_hash')
dp = Dispatcher() 

caslose = [7, 8, 10, 12, 14, 15, 19, 20, 25, 28, 29, 31, 34, 36, 37, 40, 45, 46, 50, 51, 53, 55, 57, 58]
casduo = [2, 3, 4, 5, 6, 9, 11, 13, 16, 17, 18, 21, 23, 24, 26, 27, 30, 32, 33, 35, 38, 39, 41, 42, 44, 47, 48, 49, 52, 54, 56, 59, 60, 61, 62, 63]
caswin = [1, 22, 43, 64]

correctv = "v1_0_0"
@dp.message(Command('ustart'))
async def start(message: Message):
    await message.answer(f"👋 UIlaIBot({correctv})\n/uhelp для всех комманд")

@dp.message(Command('start'), F.chat.type == "private")
async def cmd_start_private(message: Message):
    await register_user(message.from_user.id)
    await message.answer(f"👋 UIlaIBot({correctv})\n/uhelp для всех команд")
    getall = await get_all_users()
    if message.from_user.id == 1307118150:
        print(getall)

async def broadcast_news(bot: Bot, text: str):
    users = await get_all_users()
    for user_id in users:
        try:
            await bot.send_message(user_id, text)
            await mark_notified(user_id)
        except Exception:
            pass

@dicesrouter.message(Command("broadcast"))
async def cmd_broadcast(message: Message, command: CommandObject):
    if message.from_user.id != 1307118150:
        return
    text = command.args
    if not text:
        await message.answer("Укажите текст рассылки: /broadcast Новое обновление!")
        return
    await broadcast_news(message.bot, text)
    await message.answer("Рассылка завершена")

@dp.message(Command('anekdot'))
async def getfromFofls():
    Roflschat = -1002455226402

@dp.message(F.text.lower() == "p")
async def poslat(message: Message):
    #print(message.message_thread_id)
    m = message.reply_to_message.message_id
    await bot.delete_message(message.chat.id, message.message_id)
    await bot.send_message(message.chat.id, "динаху", reply_to_message_id=m)

@dp.message(Command('s'))
async def echo(message: Message, command: CommandObject):
    saying = command.args
    await bot.delete_message(message.chat.id, message.message_id)
    if message.from_user.id == 1307118150:
        if message.reply_to_message != None:
            m = message.reply_to_message.message_id
            await bot.send_message(message.chat.id, saying, reply_to_message_id=m)
        else:
            await bot.send_message(message.chat.id, saying)
    else:
        await message.answer("ю донт хэв права")
    print(message.reply_to_message.from_user.id)


drochlist = ["дроч", "Дрочить"]
@dp.message(F.text.lower() == "дроч" or F.text.lower() == "дрочить")
async def droch(message: Message):
    if (message.reply_to_message.from_user.id == 1307118150 or message.reply_to_message.from_user.id == 6335488710):
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPQDlorr7AS4Dn6FtBUX8O3SxORDNkIQACrHUAAhIUeEnjXbkEWY1xxDYE', reply_parameters=ReplyParameters(message_id=message.message_id))
        await message.answer("снижение репутации скоро...")

async def main():
    await init_db()
    dp.message.middleware(CheckUserMiddleware())
    dp.callback_query.middleware(CheckUserMiddleware())
    dp.message.middleware(ThrottlingMiddleware(default_limit=3))
    dp.callback_query.middleware(ThrottlingMiddleware(default_limit=1))
    
    dp.include_router(okakirouter)
    dp.include_router(dicesrouter)
    dp.include_router(stikrouter)
    dp.include_router(hwrouter)
    dp.include_router(lolrouter)
    #dp.include_router(airouter)
    dp.include_router(helprouter)
    dp.include_router(idearouter)
    dp.include_router(logrouter)
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('exit')
        
        