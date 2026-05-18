import asyncio
import logging
import os
from typing import List, Dict
from dotenv import load_dotenv 
from aiogram import Bot, Dispatcher, types, Router
from aiogram.filters import Command
from aiogram.types import Message
from openai import AsyncOpenAI, APIError, RateLimitError


load_dotenv()
AITOKEN = os.getenv('AITOKEN')



airouter = Router()

# Инициализация OpenAI клиента
openai_client = AsyncOpenAI(api_key=AITOKEN)

# Хранилище истории диалогов (в реальном проекте лучше использовать БД)
user_conversations: Dict[int, List[Dict[str, str]]] = {}


async def get_chatgpt_response(
    user_id: int,
    prompt: str,
    model: str = "gpt-4o-mini",
    max_tokens: int = 2000,
    temperature: float = 0.7
) -> str:
    """
    Получает ответ от ChatGPT с учетом истории диалога
    """
    try:
        # Инициализируем историю для нового пользователя
        if user_id not in user_conversations:
            user_conversations[user_id] = []
        
        # Добавляем сообщение пользователя в историю
        user_conversations[user_id].append({"role": "user", "content": prompt})
        
        # Ограничиваем историю последними 10 сообщениями (чтобы не превысить лимит токенов)
        if len(user_conversations[user_id]) > 20:  # 10 пар вопрос-ответ
            user_conversations[user_id] = user_conversations[user_id][-20:]
        
        # Отправляем запрос к API
        response = await openai_client.chat.completions.create(
            model=model,
            messages=user_conversations[user_id],
            max_tokens=max_tokens,
            temperature=temperature
        )
        
        # Получаем ответ
        reply = response.choices[0].message.content
        
        # Добавляем ответ ассистента в историю
        user_conversations[user_id].append({"role": "assistant", "content": reply})
        
        return reply
        
    except RateLimitError:
        logger.error(f"Rate limit exceeded for user {user_id}")
        return "⚠️ Слишком много запросов. Пожалуйста, подождите немного."
    except APIError as e:
        logger.error(f"OpenAI API error: {e}")
        return "❌ Произошла ошибка при обращении к AI. Попробуйте позже."
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return "❌ Произошла непредвиденная ошибка."


def split_long_message(text: str, chunk_size: int = 4000) -> List[str]:
    """
    Разбивает длинное сообщение на части для Telegram
    """
    if len(text) <= chunk_size:
        return [text]
    
    chunks = []
    while text:
        if len(text) <= chunk_size:
            chunks.append(text)
            break
        
        # Ищем последний перенос строки или пробел в пределах лимита
        split_index = text.rfind('\n', 0, chunk_size)
        if split_index == -1:
            split_index = text.rfind(' ', 0, chunk_size)
        if split_index == -1:
            split_index = chunk_size
        
        chunks.append(text[:split_index])
        text = text[split_index:].lstrip()
    
    return chunks

@airouter.message(Command("ai"))
async def chat_with_gpt_stream(message: Message):
    """
    Версия с потоковым ответом (сообщение обновляется по мере генерации)
    """
    prompt = message.text.replace("/ai", "", 1).strip()
    
    if not prompt:
        await message.answer("🤖 Пожалуйста, напишите ваш вопрос")
        return
    
    # Отправляем начальное сообщение
    status_msg = await message.answer("🤔 Думаю...")
    
    try:
        full_response = ""
        stream = await openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            stream=True
        )
        
        async for chunk in stream:
            if chunk.choices[0].delta.content:
                full_response += chunk.choices[0].delta.content
                # Обновляем сообщение каждые 50 символов для оптимизации
                if len(full_response) % 50 == 0:
                    try:
                        await status_msg.edit_text(full_response + "▌")
                    except:
                        pass
        
        # Финальное обновление
        await status_msg.edit_text(full_response)
        
    except Exception as e:
        await status_msg.edit_text(f"❌ Ошибка: {str(e)}")


@airouter.message(Command("clear_context"))
async def clear_context(message: Message):
    """
    Очищает историю диалога для пользователя
    """
    user_id = message.from_user.id
    if user_id in user_conversations:
        del user_conversations[user_id]
    await message.answer("🧹 Контекст диалога очищен!")

