import asyncio
import time
import logging
from typing import Any, Awaitable, Callable, Dict, MutableMapping, Optional, Union
from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery, Update, TelegramObject
from aiogram.dispatcher.flags import get_flag
from db.gamedb import is_user_started, register_user, unregister_user
from aiogram.exceptions import TelegramForbiddenError

logger = logging.getLogger(__name__)


throttle_storage: MutableMapping[str, float] = {}


def rate_limit(limit: float, key: Optional[str] = None):
    def decorator(func):
        setattr(func, '__rate_limit__', {
            'limit': limit,
            'key': key
        })
        return func
    return decorator


class ThrottlingMiddleware(BaseMiddleware):
    def __init__(self, default_limit: float = 1.0, default_key_prefix: str = "antiflood"):
        self.default_limit = default_limit
        self.default_key_prefix = default_key_prefix
        super().__init__()

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        # Получаем реального обработчика (если это роутер, берём внутренний handler.callback)
        real_handler = data.get("handler")
        if real_handler is None:
            return await handler(event, data)

        # Извлекаем флаг, установленный декоратором @rate_limit
        rate_limit_flag = getattr(real_handler.callback, '__rate_limit__', None)

        if rate_limit_flag:
            limit = rate_limit_flag['limit']
            custom_key = rate_limit_flag['key']
        else:
            limit = self.default_limit
            custom_key = None

        # Определяем ключ блокировки
        if custom_key:
            key = f"{self.default_key_prefix}_{custom_key}"
        elif hasattr(real_handler, 'callback') and hasattr(real_handler.callback, '__name__'):
            key = f"{self.default_key_prefix}_{real_handler.callback.__name__}"
        else:
            key = f"{self.default_key_prefix}_unknown"

        # Добавляем ID пользователя, чтобы блокировка была персональной
        user_id = self._get_user_id(event)
        if user_id:
            key = f"{key}_{user_id}"

        # Проверяем, можно ли выполнить
        now = time.time()
        last_call = throttle_storage.get(key, 0)

        if now - last_call < limit:
            # Блокировка активна - вычисляем сколько осталось ждать
            wait_time = limit - (now - last_call)
            logger.info(f"Throttled: key={key}, wait={wait_time:.2f}s")

            # НЕ вызываем обработчик
            return

        # Обновляем время последнего вызова
        throttle_storage[key] = now

        # Вызываем оригинальный обработчик
        return await handler(event, data)

    def _get_user_id(self, event: TelegramObject) -> Optional[int]:
        """Извлекает ID пользователя из события"""
        if isinstance(event, Message):
            return event.from_user.id if event.from_user else None
        elif isinstance(event, CallbackQuery):
            return event.from_user.id if event.from_user else None
        return None

    @classmethod
    def clear_storage(cls):
        """Очищает всё хранилище (полезно при перезапуске)"""
        throttle_storage.clear()


#                                CHECK_REG


class CheckUserMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        try:
            if isinstance(event, Message):
                user_id = event.from_user.id
                if event.chat.type == "private":
                    await register_user(user_id)  # авторегистрация при ЛЮБОМ сообщении в личку
                if event.text and event.text.startswith('/'):
                    cmd = event.text.split()[0]
                    if cmd != '/start' and not await is_user_started(user_id):
                        await event.answer("Сначала напишите /start в личные сообщения боту, чтобы зарегистрироваться")
                        return
            elif isinstance(event, CallbackQuery):
                user_id = event.from_user.id
                if not await is_user_started(user_id):
                    await event.answer("Сначала напишите любое сообщение в личные сообщения боту", show_alert=True)
                    return
            return await handler(event, data)
        except TelegramForbiddenError:
            if hasattr(event, 'from_user') and event.from_user:
                await unregister_user(event.from_user.id)
                logger.info(f"Пользователь {event.from_user.id} заблокировал бота, удалён из рассылки")
            return

