import asyncio
import logging
import os
from dotenv import load_dotenv 
from aiogram import Bot, Dispatcher, types, Router
from aiogram.filters import Command
from aiogram.methods import DeleteWebhook
from aiogram.types import Message
import openai
from openai import AsyncOpenAI


load_dotenv()
aitoken = os.getenv('AITOKEN')
logging.basicConfig(level=logging.INFO)
airouter = Router()

openai_client = AsyncOpenAI(api_key=aitoken)

"""
async def get_chatgpt_response(prompt: str) -> str:
    response = await openai_client.chat.completions.create(
        model="gpt-5.2",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
"""

@airouter.message(Command("ai"))
async def chat_with_gpt(message: types.Message):
    # Убираем команду /ai
    prompt = message.text.replace("/ai", "", 1).strip()
    response = await openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    

    reply = response.choices[0].message.content
    await message.answer(reply)