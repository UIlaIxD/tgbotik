from aiogram import Bot, Router, types
from aiogram.filters import Command
from aiogram.types import Message
import asyncio
import random
from db.gamedb import update_score, get_user_score, get_leaderboard, get_user_rank

testgamerouter = Router()

@testgamerouter.message(Command("play"))
async def cmd_play(message: Message):
    user_id = message.from_user.id
    outcome = random.choice(["win", "lose", "draw"])
    
    points_map = {"win": 10, "lose": -5, "draw": 3}
    points = points_map[outcome]
    
    await update_score(user_id, points)
    current_score = await get_user_score(user_id)
    
    emoji_map = {"win": "🎉", "lose": "😞", "draw": "🤝"}
    await message.answer(
        f"{emoji_map[outcome]} {outcome.upper()}! {points:+d} очков\n"
        f"Текущий счёт: {current_score}"
    )

@testgamerouter.message(Command("leaderboard"))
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

@testgamerouter.message(Command("score"))
async def cmd_score(message: Message):
    user_id = message.from_user.id
    score = await get_user_score(user_id)
    rank = await get_user_rank(user_id)
    
    await message.answer(
        f"Ваше количество очков: {score}\n"
        f"Место в рейтинге: #{rank if rank else '—'}"
    )

