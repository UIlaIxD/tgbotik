import asyncio
from aiogram import Dispatcher, Router, Bot, F
from aiogram.types import Message, Sticker, ReplyParameters, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

idearouter = Router()

class IdeaForm(StatesGroup):
    waiting_for_idea = State()

@idearouter.message(Command('idea'))
async def getidea(message: Message, state: FSMContext):
    await message.answer("💡Отправьте идею одним следующим сообщением\n(это может быть стикер, команда, ...)")
    # Устанавливаем состояние "ожидание идеи"
    await state.set_state(IdeaForm.waiting_for_idea)

# Обработчик, который ловит ЛЮБОЕ сообщение в состоянии waiting_for_idea
@idearouter.message(StateFilter(IdeaForm.waiting_for_idea))
async def process_idea(message: Message, state: FSMContext, bot: Bot):
    target_chat_id = -1002620398013
    predlozhka=3234
    await bot.forward_message(
        chat_id=target_chat_id,
        message_thread_id=predlozhka,
        from_chat_id=message.chat.id,
        message_id=message.message_id
    )
    await message.answer("✅ Спасибо,ваша идея сохранена.!.")

    # Завершаем состояние
    await state.clear()


