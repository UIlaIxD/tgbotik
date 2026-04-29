import asyncio
import random
import time
from aiogram import Router, Bot, F
from aiogram.types.dice import DiceEmoji
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, ReplyParameters, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from db.gamedb import update_score, get_user_score, get_leaderboard, get_user_rank, set_mode, get_mode

global randvalue
dicesrouter = Router()

caslose = [7, 8, 10, 12, 14, 15, 19, 20, 25, 28, 29, 31, 34, 36, 37, 40, 45, 46, 50, 51, 53, 55, 57, 58]
casduo = [2, 3, 4, 5, 6, 9, 11, 13, 16, 17, 18, 21, 23, 24, 26, 27, 30, 32, 33, 35, 38, 39, 41, 42, 44, 47, 48, 49, 52, 54, 56, 59, 60, 61, 62, 63]
caswin = [1, 22, 43, 64]

def rand():
    global randvalue
    randvalue = random.randint(1, 2)


async def choice(message: Message, game: str):
    await message.answer("Выберите ставку", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Изменить ставку", callback_data='editbet')], [InlineKeyboardButton(text='Продолжить', callback_data=game)]]))

@dicesrouter.message(Command('gamemode'))
async def gamemode(message: Message):
    mode = await get_mode(message.from_user.id)
    normal_text = '✅Обычный' if not mode else 'Обычный'
    cas_text = 'Казино' if not mode else '✅Казино'
    await message.answer("Выберите режим:\n\n~ Обычный: при использовании игровых команд стикеры будут оправляться сразу, без очков\n~ Казино: игры на очки\n\nВыбрав режим, команды будут работать тем или иным образом до того, пока вы его не поменяете", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=normal_text, callback_data='normal'), InlineKeyboardButton(text=cas_text, callback_data='cas')]]))

@dicesrouter.callback_query(F.data == 'normal')
async def modenorm(callback: CallbackQuery):
    await callback.message.edit_text("Выберите режим:\n\n~ Обычный: при использовании игровых команд стикеры будут оправляться сразу, без очков\n~ Казино: игры на очки\n\nВыбрав режим, команды будут работать тем или иным образом до того, пока вы его не поменяете", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='✅Обычный', callback_data='normal'), InlineKeyboardButton(text='Казино', callback_data='cas')]]))
    await set_mode(callback.from_user.id, False)

@dicesrouter.callback_query(F.data == 'cas')
async def modecas(callback: CallbackQuery):
    await callback.message.edit_text("Выберите режим:\n\n~ Обычный: при использовании игровых команд стикеры будут оправляться сразу, без очков\n~ Казино: игры на очки\n\nВыбрав режим, команды будут работать тем или иным образом до того, пока вы его не поменяете", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Обычный', callback_data='normal'), InlineKeyboardButton(text='✅Казино', callback_data='cas')]]))
    await set_mode(callback.from_user.id, True)


#                                777


async def slots(message: Message, bot: Bot):
    await c.bot.send_sticker(c.message.chat.id, 'CAACAgIAAxkBAAEOF_hn1v7eMRPeKjHV3MEM24j6-MCHUwACZXMAAvjhsEpI0O_5SB1XnjYE', message_thread_id=c.message.message_thread_id)
    await asyncio.sleep(2.2)
    await c.bot.delete_message(c.message.chat.id, c.message.message_id+1)
    result = await c.message.answer_dice(emoji = DiceEmoji.SLOT_MACHINE)
    # await c.message.answer(str(result.dice.value))
    if result.dice.value in caslose:
        points = -10
        await asyncio.sleep(3)
        await c.bot.send_sticker(c.message.chat.id, "CAACAgIAAxkBAAEOGAABZ9cAAU4tOhA_xWh5K3AftQ1k06vcAAL-LAACfVu4S1e6n5Rzp8WKNgQ", message_thread_id=c.message.message_thread_id)

    elif result.dice.value in casduo:
        points = 5
        await asyncio.sleep(3)
        await c.bot.send_sticker(c.message.chat.id, "CAACAgIAAxkBAAEOGbRn2A7bnccY55FdXBpi4wK0tTfKpgACLGgAAgd5wUpCOiZZ-eYknjYE", message_thread_id=c.message.message_thread_id)

    elif result.dice.value in caswin:
        points = 100
        await asyncio.sleep(3)
        await c.bot.send_sticker(c.message.chat.id, "CAACAgIAAxkBAAEOH1Rn26b6EHUUBCmDPS_m93qgRp8txQACa3AAAnvJ2Ur1BH4FE_wL1zYE", message_thread_id=c.message.message_thread_id)


@dicesrouter.message(Command('777'))
async def play_slots(message: Message):
    mode = await get_mode(message.from_user.id)
    if mode:
        game = '777'
        await choice(message, game)
    else:
        await slots(message, bot)

@dicesrouter.callback_query(F.data == '777')
async def slots_call(c: CallbackQuery, bot: Bot):
    await slots(c.message, bot)

#                                FOOTBIK


async def football(message: Message, bot: Bot):
    result = await c.message.answer_dice(emoji = DiceEmoji.FOOTBALL)
    await c.message.answer(str(result.dice.value))
    if result.dice.value in [1, 2]:
        pass
    if result.dice.value in [3, 4, 5]:
        await asyncio.sleep(3.2)
        await c.bot.send_sticker(c.message.chat.id, 'CAACAgIAAxkBAAEOF_xn1v_gygl6Me6PlX-E0t-jIV2Q7gAC_2sAAqJDuEqO4dJb14g9izYE', message_thread_id=c.message.message_thread_id)

@dicesrouter.message(Command('footbik'))
async def play_football(message: Message):
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'footbik'
        await choice(message, game)
    else:
        await football(message, bot)

@dicesrouter.callback_query(F.data == 'footbik')
async def football_call(c: CallbackQuery, bot: Bot):
    await slots(c.message, bot)


#                                BASKET


async def basketball(message: Message, bot: Bot):
    await c.bot.delete_message(c.message.chat.id, c.message.message_id)
    result = await c.message.answer_dice(emoji = DiceEmoji.BASKETBALL)
    if result.dice.value in [4, 5]:
        rand()
        if randvalue == 1:
            await asyncio.sleep(3.5)
            await c.bot.send_sticker(c.message.chat.id, "CAACAgIAAxkBAAEOF_5n1v_9lq6aa3E3EsvwHo-bMllVwQAC2mUAAjLHuUh_X0a94GwmTDYE", message_thread_id=c.message.message_thread_id)
        elif randvalue == 2:
            await asyncio.sleep(3.5)
            await c.bot.send_sticker(c.message.chat.id, "CAACAgIAAxkBAAEOGWVn2AHOHQOmW2y9_Cexb06mgzKZqwAClW0AAuZOwEpGLpiQKo7usDYE", message_thread_id=c.message.message_thread_id)
    if result.dice.value == 3:
            await asyncio.sleep(3.5)
            await c.bot.send_sticker(c.message.chat.id, "CAACAgIAAxkBAAEOH2Fn27VRl1IUaQ-ClpnXMxwH4TCq-gACVhMAAiY0qEl6mTdDjkmdUzYE", message_thread_id=c.message.message_thread_id)
    #await message.answer(str(result.dice.value))
    if result.dice.value in [1, 2]:
        await asyncio.sleep(3.5)
        await c.bot.send_sticker(c.message.chat.id, "CAACAgIAAxkBAAEOIM1n3PakyNYKgBShAf6IAXVMwBOzewACoQoAAkPzkEsBtfl0U9zjOjYE", message_thread_id=c.message.message_thread_id)

@dicesrouter.message(Command('basket'))
async def play_basketball(message: Message):
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'basket'
        await choice(message, game)
    else:
        await basketball(message, bot)

@dicesrouter.callback_query(F.data == 'basket')
async def basketball_call(c: CallbackQuery, bot: Bot):
    await basket(c.message)


#                                DICE


async def dice(message: Message, bot: Bot):
    await c.bot.send_sticker(c.message.chat.id, 'CAACAgIAAxkBAAEOGWBn1_5aZAy_HmP6nQye8fWFWZPy3QAClWsAAgJrwUoqfojSb1iAhDYE', message_thread_id=c.message.message_thread_id)
    await asyncio.sleep(2.2)
    await c.bot.delete_message(c.message.chat.id, c.message.message_id+1)
    result = await c.message.answer_dice(emoji = DiceEmoji.DICE)
    #await c.message.answer(str(result.dice.value))

@dicesrouter.message(Command('kosti'))
async def play_dice(message: Message):
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'kosti'
        await choice(message, game)
    else:
        await dice(message, bot)

@dicesrouter.callback_query(F.data == 'kosti')
async def dice_call(c: CallbackQuery, bot: Bot):
    await dice(c.message, bot)


#                                BOWLING


async def bowling(message: Message, bot: Bot):
    result = await c.message.answer_dice(emoji = DiceEmoji.BOWLING)
    #await c.message.answer(str(result.dice.value))


@dicesrouter.message(Command('bigyaitsa'))
async def play_bowling(message: Message):
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'bigyaitsa'
        await choice(message, game)
    else:
        await bowling(message, bot)

@dicesrouter.callback_query(F.data == 'bigyaitsa')
async def bowling_call(c: CallbackQuery, bot: Bot):
    await bowling(c.message, bot)


#                                DART


async def dart(message: Message, bot: Bot):
    result = await c.message.answer_dice(emoji = DiceEmoji.DART)
    #await message.answer(str(result.dice.value))

@dicesrouter.message(Command('dart'))
async def play_dart(message: Message):
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'dart'
        await choice(message, game)
    else:
        await dart(message, bot)

@dicesrouter.callback_query(F.data == 'dart')
async def dart_call(c: CallbackQuery, bot: Bot):
    await dart(c.message, bot)

