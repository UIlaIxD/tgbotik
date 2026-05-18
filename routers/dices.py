import asyncio
import random
import time
from aiogram import Router, Bot, F
from aiogram.types.dice import DiceEmoji
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, ReplyParameters, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from db.gamedb import update_score, set_score, get_user_score, get_leaderboard, get_user_rank, set_mode, get_mode, get_remaining_plays, increment_daily_plays, register_user, is_user_started

global randvalue
dicesrouter = Router()

DAILY_LIMIT = 3

def rand():
    global randvalue
    randvalue = random.randint(1, 2)


class BetState(StatesGroup):
    bet = State()


async def choice(message: Message, state: FSMContext, game: str, standard_points: str, mult_points: str, bet: int):
    await state.update_data(game=game, standard_points=standard_points, mult_points=mult_points)
    await message.answer(f"Выберите ставку\n\nЕсли не изменять ставку для игры {game} вы сможете получить {standard_points} очков\n\nЕсли менять ставку, ваши очки претерпят изменения: {mult_points}", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Изменить ставку", callback_data='editbet')], [InlineKeyboardButton(text='Продолжить', callback_data=game)]]))

@dicesrouter.callback_query(F.data == 'editbet')
async def edit_bet(c: CallbackQuery, state: FSMContext):
    score = await get_user_score(c.from_user.id)
    if score < 1:
        await c.answer("Чтобы изменить ставку вам нужно иметь баланс больше 0", show_alert=True)
        return
    await state.update_data(choice_msg_id=c.message.message_id, choice_chat_id=c.message.chat.id)
    await c.message.edit_text('Напишите количество очков которое хотите поставить\n\nЧисло должно быть целым неотрицательным, у игрока должен быть баланс больше 0\nЕсли передумали менять ставку введите "0"')
    await state.set_state(BetState.bet)
    await c.answer()

@dicesrouter.message(BetState.bet)
async def process_bet(message: Message, bot: Bot, state: FSMContext):
    data = await state.get_data()
    try:
        bet = int(message.text)
    except ValueError:
        await bot.delete_message(message.chat.id, message.message_id)
        await bot.edit_message_text(chat_id=message.chat.id, message_id=data['choice_msg_id'], text=f"Выберите ставку\n\nЕсли не изменять ставку для игры {data['game']} вы сможете получить {data['standard_points']} очков\n\nЕсли менять ставку, ваши очки претерпят изменения: {data['mult_points']}", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Изменить ставку", callback_data='editbet')], [InlineKeyboardButton(text='Продолжить', callback_data=data['game'])]]))
        await state.set_state(None)
        return
    if bet < 0:
        await bot.delete_message(message.chat.id, message.message_id)
        await bot.edit_message_text(chat_id=message.chat.id, message_id=data['choice_msg_id'], text=f"Выберите ставку\n\nЕсли не изменять ставку для игры {data['game']} вы сможете получить {data['standard_points']} очков\n\nЕсли менять ставку, ваши очки претерпят изменения: {data['mult_points']}", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Изменить ставку", callback_data='editbet')], [InlineKeyboardButton(text='Продолжить', callback_data=data['game'])]]))
        await state.set_state(None)
        return
    score = await get_user_score(message.from_user.id)
    if bet > score:
        await bot.edit_message_text(chat_id=message.chat.id, message_id=data['choice_msg_id'], text=f"Выберите ставку\n\nЕсли не изменять ставку для игры {data['game']} вы сможете получить {data['standard_points']} очков\n\nЕсли менять ставку, ваши очки претерпят изменения: {data['mult_points']}", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Изменить ставку", callback_data='editbet')], [InlineKeyboardButton(text='Продолжить', callback_data=data['game'])]]))
        await message.answer(f"Недостаточно очков. Ваш баланс: {score}")
        await state.set_state(None)
        return
    
    await bot.delete_message(message.chat.id, message.message_id)
    await state.update_data(bet=bet)
    await state.set_state(None)
    
    if bet != 0:
        await bot.edit_message_text(chat_id=message.chat.id, message_id=data['choice_msg_id'], text=f"Ставка для игры: {bet}", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Изменить ставку", callback_data='editbet')], [InlineKeyboardButton(text='Продолжить', callback_data=data['game'])]]))
        return
    await bot.edit_message_text(chat_id=message.chat.id, message_id=data['choice_msg_id'], text=f"Выберите ставку\n\nЕсли не изменять ставку для игры {data['game']} вы сможете получить {data['standard_points']} очков\n\nЕсли менять ставку, ваши очки претерпят изменения: {data['mult_points']}", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Изменить ставку", callback_data='editbet')], [InlineKeyboardButton(text='Продолжить', callback_data=data['game'])]]))


#                                gamemode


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
    await callback.answer()

@dicesrouter.callback_query(F.data == 'cas')
async def modecas(callback: CallbackQuery):
    await callback.message.edit_text("Выберите режим:\n\n~ Обычный: при использовании игровых команд стикеры будут оправляться сразу, без очков\n~ Казино: игры на очки\n\nВыбрав режим, команды будут работать тем или иным образом до того, пока вы его не поменяете", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Обычный', callback_data='normal'), InlineKeyboardButton(text='✅Казино', callback_data='cas')]]))
    await set_mode(callback.from_user.id, True)
    await callback.answer()


#                                777


async def slots(message: Message, bot: Bot):
    caslose = [7, 8, 10, 12, 14, 15, 19, 20, 25, 28, 29, 31, 34, 36, 37, 40, 45, 46, 50, 51, 53, 55, 57, 58]
    casduo = [2, 3, 4, 5, 6, 9, 11, 13, 16, 17, 18, 21, 23, 24, 26, 27, 30, 32, 33, 35, 38, 39, 41, 42, 44, 47, 48, 49, 52, 54, 56, 59, 60, 61, 62, 63]
    caswin = [1, 22, 43, 64]
    stresult = "lose" #lose по умолчанию
    todel=await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEOF_hn1v7eMRPeKjHV3MEM24j6-MCHUwACZXMAAvjhsEpI0O_5SB1XnjYE', message_thread_id=message.message_thread_id)
    await asyncio.sleep(2.2)
    await bot.delete_message(message.chat.id, todel.message_id)
    result = await message.answer_dice(emoji = DiceEmoji.SLOT_MACHINE)
    # await message.answer(str(result.dice.value))
    if result.dice.value in caslose:
        await asyncio.sleep(3.3)
        await bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOGAABZ9cAAU4tOhA_xWh5K3AftQ1k06vcAAL-LAACfVu4S1e6n5Rzp8WKNgQ", message_thread_id=message.message_thread_id)
        return [-10, stresult]

    elif result.dice.value in casduo:
        stresult = "duo"
        await asyncio.sleep(3.3)
        await bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOGbRn2A7bnccY55FdXBpi4wK0tTfKpgACLGgAAgd5wUpCOiZZ-eYknjYE", message_thread_id=message.message_thread_id)
        return [8, stresult]

    elif result.dice.value in caswin:
        stresult = "win"
        await asyncio.sleep(3.3)
        await bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOH1Rn26b6EHUUBCmDPS_m93qgRp8txQACa3AAAnvJ2Ur1BH4FE_wL1zYE", message_thread_id=message.message_thread_id)
        return [100, stresult]


@dicesrouter.message(Command('777'))
async def play_slots(message: Message, bot: Bot, state: FSMContext):
    remaining = await get_remaining_plays(message.from_user.id, '777', DAILY_LIMIT)
    if remaining <= 0:
        username = message.from_user.full_name
        await message.answer(f"{username}, для вас лимит этой игры на сегодня исчерпан")
        return
    
    standard_points = "-10/+8/+100"
    mult_points = "-ставка/+0,8×ставка/+10×ставка"
    mode = await get_mode(message.from_user.id)
    if mode:
        game = '777'
        await choice(message, state, game, standard_points, mult_points, 0)
    else:
        await slots(message, bot)

@dicesrouter.callback_query(F.data == '777')
async def slots_call(c: CallbackQuery, bot: Bot, state: FSMContext):
    await c.answer()
    data = await state.get_data()
    bet = data.get('bet', 0)
    await bot.delete_message(c.message.chat.id, c.message.message_id)
    resultgame = await slots(c.message, bot)
    points = resultgame[0]
    if bet != 0:
        if resultgame[1] == "lose":
            points = -1 * bet
        elif resultgame[1] == "duo":
            points = round(0.8 * bet)
        elif resultgame[1] == "win":
            points = 10 * bet
    await update_score(c.message, c.from_user.id, points, bet)
    await increment_daily_plays(c.from_user.id, '777')
    await state.clear()


#                                FOOTBIK


async def football(message: Message, bot: Bot):
    stresult = "lose"
    result = await message.answer_dice(emoji = DiceEmoji.FOOTBALL)
    #await message.answer(str(result.dice.value))
    if result.dice.value in [1, 2]:
        return [-15, stresult]
    if result.dice.value in [3, 4, 5]:
        stresult = "win"
        await asyncio.sleep(3.2)
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEOF_xn1v_gygl6Me6PlX-E0t-jIV2Q7gAC_2sAAqJDuEqO4dJb14g9izYE', message_thread_id=message.message_thread_id)
        return [10, stresult]

@dicesrouter.message(Command('footbik'))
async def play_football(message: Message, bot: Bot, state: FSMContext):
    remaining = await get_remaining_plays(message.from_user.id, 'footbik', DAILY_LIMIT)
    if remaining <= 0:
        username = message.from_user.full_name
        await message.answer(f"{username}, для вас лимит этой игры на сегодня исчерпан")
        return
    
    standard_points = "-15/+10"
    mult_points = "-ставка/+0,75×ставка"
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'footbik'
        await choice(message, state, game, standard_points, mult_points, 0)
    else:
        await football(message, bot)

@dicesrouter.callback_query(F.data == 'footbik')
async def football_call(c: CallbackQuery, bot: Bot, state: FSMContext):
    await c.answer()
    data = await state.get_data()
    bet = data.get('bet', 0)
    await bot.delete_message(c.message.chat.id, c.message.message_id)
    resultgame = await football(c.message, bot)
    points = resultgame[0]
    if bet != 0:
        if resultgame[1] == "lose":
            points = -1 * bet
        if resultgame[1] == "win":
            points = round(0.75 * bet)
    await update_score(c.message, c.from_user.id, points, bet)
    await increment_daily_plays(c.from_user.id, 'footbik')
    await state.clear()


#                                BASKET


async def basketball(message: Message, bot: Bot):
    stresult = "lose"
    result = await message.answer_dice(emoji = DiceEmoji.BASKETBALL)
    #await message.answer(str(result.dice.value))
    if result.dice.value in [4, 5]:
        stresult = "win"
        rand()
        if randvalue == 1:
            await asyncio.sleep(3.5)
            await bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOF_5n1v_9lq6aa3E3EsvwHo-bMllVwQAC2mUAAjLHuUh_X0a94GwmTDYE", message_thread_id=message.message_thread_id)
        elif randvalue == 2:
            await asyncio.sleep(3.5)
            await bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOGWVn2AHOHQOmW2y9_Cexb06mgzKZqwAClW0AAuZOwEpGLpiQKo7usDYE", message_thread_id=message.message_thread_id)
        return [20, stresult]
    elif result.dice.value == 3:
        stresult = "loser"
        await asyncio.sleep(3.5)
        await bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOH2Fn27VRl1IUaQ-ClpnXMxwH4TCq-gACVhMAAiY0qEl6mTdDjkmdUzYE", message_thread_id=message.message_thread_id)
        return [-30, stresult]
    elif result.dice.value in [1, 2]:
        await asyncio.sleep(3.5)
        await bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOIM1n3PakyNYKgBShAf6IAXVMwBOzewACoQoAAkPzkEsBtfl0U9zjOjYE", message_thread_id=message.message_thread_id)
        return [-10, stresult]

@dicesrouter.message(Command('basket'))
async def play_basketball(message: Message, bot: Bot, state: FSMContext):
    remaining = await get_remaining_plays(message.from_user.id, 'basket', DAILY_LIMIT)
    if remaining <= 0:
        username = message.from_user.full_name
        await message.answer(f"{username}, для вас лимит этой игры на сегодня исчерпан")
        return
    standard_points = "-30/-10/+20"
    mult_points = "-3×ставка/-ставка/+2×ставка"
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'basket'
        await choice(message, state, game, standard_points, mult_points, 0)
    else:
        await basketball(message, bot)

@dicesrouter.callback_query(F.data == 'basket')
async def basketball_call(c: CallbackQuery, bot: Bot, state: FSMContext):
    await c.answer()
    data = await state.get_data()
    bet = data.get('bet', 0)
    await bot.delete_message(c.message.chat.id, c.message.message_id)
    resultgame = await basketball(c.message, bot)
    points = resultgame[0]
    if bet != 0:
        if resultgame[1] == "win":
            points = 2 * bet
        elif resultgame[1] == "lose":
            points = -1 * bet
        elif resultgame[1] == "loser":
            points = -3 * bet
    await update_score(c.message, c.from_user.id, points, bet)
    await increment_daily_plays(c.from_user.id, 'basket')
    await state.clear()


#                                DICE


async def dice(message: Message, bot: Bot):
    todel=await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEOGWBn1_5aZAy_HmP6nQye8fWFWZPy3QAClWsAAgJrwUoqfojSb1iAhDYE', message_thread_id=message.message_thread_id)
    await asyncio.sleep(2.2)
    await bot.delete_message(message.chat.id, todel.message_id)
    result = await message.answer_dice(emoji = DiceEmoji.DICE)
    if result.dice.value == 1:
        return 1
    elif result.dice.value == 2:
        return 2
    elif result.dice.value == 3:
        return 3
    elif result.dice.value == 4:
        return 4
    elif result.dice.value == 5:
        return 5
    elif result.dice.value == 6:
        return 6

@dicesrouter.message(Command('kosti'))
async def play_dice(message: Message, bot: Bot):
    remaining = await get_remaining_plays(message.from_user.id, 'kosti', DAILY_LIMIT)
    if remaining <= 0:
        username = message.from_user.full_name
        await message.answer(f"{username}, для вас лимит этой игры на сегодня исчерпан")
        return
    
    standard_points = "1/2/3/4/5/6"
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'kosti'
        await message.answer(f"В игре {game} вы сможете получить {standard_points} очков\n\nПозже у вас будет возможность увеличить выигрыш", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Продолжить', callback_data=game)]]))
    else:
        await dice(message, bot)

@dicesrouter.callback_query(F.data == 'kosti')
async def dice_call(c: CallbackQuery, bot: Bot):
    await c.answer()
    await bot.delete_message(c.message.chat.id, c.message.message_id)
    points = await dice(c.message, bot)
    await update_score(c.message, c.from_user.id, points, 0)
    await increment_daily_plays(c.from_user.id, 'kosti')


#                                BOWLING


async def bowling(message: Message, bot: Bot):
    stresult = "1"
    result = await message.answer_dice(emoji = DiceEmoji.BOWLING)
    #await message.answer(str(result.dice.value))
    if result.dice.value == 1:
        return [-36, stresult]
    elif result.dice.value == 2:
        stresult = "2"
        return [4, stresult]
    elif result.dice.value == 3:
        stresult = "3"
        return [12, stresult]
    elif result.dice.value == 4:
        stresult = "4"
        return [16, stresult]
    elif result.dice.value == 5:
        stresult = "5"
        return [20, stresult]
    elif result.dice.value == 6:
        stresult = "6"
        return [24, stresult]

@dicesrouter.message(Command('bowling'))
async def play_bowling(message: Message, bot: Bot, state: FSMContext):
    remaining = await get_remaining_plays(message.from_user.id, 'bowling', DAILY_LIMIT)
    if remaining <= 0:
        username = message.from_user.full_name
        await message.answer(f"{username}, для вас лимит этой игры на сегодня исчерпан")
        return
    standard_points = "-24/4/12/16/20/24"
    mult_points = "-1,5×ставка/+0,15×ставка/+0,5×ставка/+0,67×ставка/+0,85×ставка/+ставка"
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'bowling'
        await choice(message, state, game, standard_points, mult_points, 0)
    else:
        await bowling(message, bot)

@dicesrouter.callback_query(F.data == 'bowling')
async def bowling_call(c: CallbackQuery, bot: Bot, state: FSMContext):
    await c.answer()
    data = await state.get_data()
    bet = data.get('bet', 0)
    await bot.delete_message(c.message.chat.id, c.message.message_id)
    resultgame = await bowling(c.message, bot)
    points = resultgame[0]
    if bet != 0:
        if resultgame[1] == "1":
            points = round(-1.5 * bet)
        elif resultgame[1] == "2":
            points = round(0.15 * bet)
        elif resultgame[1] == "3":
            points = round(0.5 * bet)
        elif resultgame[1] == "4":
            points = round(0.67 * bet)
        elif resultgame[1] == "5":
            points = round(0.85 * bet)
        elif resultgame[1] == "6":
            points = bet
    await update_score(c.message, c.from_user.id, points, bet)
    await increment_daily_plays(c.from_user.id, 'bowling')
    await state.clear()


#                                DART


async def dart(message: Message, bot: Bot):
    stresult = "1"
    result = await message.answer_dice(emoji = DiceEmoji.DART)
    #await message.answer(str(result.dice.value))
    if result.dice.value == 1:
        return [-30, stresult]
    elif result.dice.value == 2:
        stresult = "2"
        return [1, stresult]
    elif result.dice.value == 3:
        stresult = "3"
        return [5, stresult]
    elif result.dice.value == 4:
        stresult = "4"
        return [10, stresult]
    elif result.dice.value == 5:
        stresult = "5"
        return [15, stresult]
    elif result.dice.value == 6:
        stresult = "6"
        return [20, stresult]

@dicesrouter.message(Command('dart'))
async def play_dart(message: Message, bot: Bot, state: FSMContext):
    remaining = await get_remaining_plays(message.from_user.id, 'dart', DAILY_LIMIT)
    if remaining <= 0:
        username = message.from_user.full_name
        await message.answer(f"{username}, для вас лимит этой игры на сегодня исчерпан")
        return
    standard_points = "-30/1/5/10/15/20"
    mult_points = "-1,5×ставка/+0,03×ставка/+0,15×ставка/+0,3×ставка/+0,5×ставка/+ставка"
    mode = await get_mode(message.from_user.id)
    if mode:
        game = 'dart'
        await choice(message, state, game, standard_points, mult_points, 0)
    else:
        await dart(message, bot)

@dicesrouter.callback_query(F.data == 'dart')
async def dart_call(c: CallbackQuery, bot: Bot, state: FSMContext):
    await c.answer()
    data = await state.get_data()
    bet = data.get('bet', 0)
    await bot.delete_message(c.message.chat.id, c.message.message_id)
    resultgame = await dart(c.message, bot)
    points = resultgame[0]
    if bet != 0:
        print(resultgame[1])
        if resultgame[1] == "1":
            points = round(-1.5 * bet)
        elif resultgame[1] == "2":
            points = round(0.03 * bet)
        elif resultgame[1] == "3":
            points = round(0.15 * bet)
        elif resultgame[1] == "4":
            points = round(0.3 * bet)
        elif resultgame[1] == "5":
            points = round(0.5 * bet)
        elif resultgame[1] == "6":
            points = bet
    await update_score(c.message, c.from_user.id, points, bet)
    await increment_daily_plays(c.from_user.id, 'dart')
    await state.clear()

#                                OTHER

@dicesrouter.message(Command("leaderboard"))
async def cmd_leaderboard(message: Message):
    leaders = await get_leaderboard(10)
    if not leaders:
        await message.answer("Таблица лидеров пуста")
        return
    text = "🏆 Топ игроков:\n\n"
    for i, player in enumerate(leaders, 1):
        text += f"{i}. ID: {player['user_id']} — {player['score']} очков\n"
    user_rank = await get_user_rank(message.from_user.id)
    user_score = await get_user_score(message.from_user.id)
    if user_rank:
        text += f"\nТвоё место: #{user_rank} ({user_score} очков)"
    await message.answer(text)

@dicesrouter.message(Command("score"))
async def cmd_score(message: Message):
    user_id = message.from_user.id
    username = message.from_user.full_name
    if message.reply_to_message != None:
        user_id = message.reply_to_message.from_user.id
        username = message.reply_to_message.from_user.full_name
    score = await get_user_score(user_id)
    rank = await get_user_rank(user_id)
    await message.answer(
        f"Количество очков пользователя {username}: {score}\n"
        f"Место в рейтинге: #{rank if rank else '—'}")

@dicesrouter.message(Command("setscore"))
async def fortest(message: Message, command: CommandObject):
    print(f"Raw args: {repr(command.args)}")
    saying = command.args
    if message.from_user.id == 1307118150:
        user_id = 1307118150
        if message.reply_to_message != None:
            user_id = message.reply_to_message.from_user.id
        await set_score(user_id, saying)
        

