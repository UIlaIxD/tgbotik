import re
from aiogram import Router, F
from aiogram.types import Message

stikrouter = Router()

# Словарь: скомпилированный паттерн -> ID стикера
# Ключ exact=True означает, что сообщение должно состоять ТОЛЬКО из этой фразы (как ваш .in_)
STICKER_RULES = [
    (
        re.compile(r"^(ЧАВО|ЧЕВО|ЧЕГО)[?!.]*$", re.IGNORECASE),
        "CAACAgIAAxkBAAEPRMdosKBbbJbp6CeO6KFeqCKPKx8QOAACwXwAAmzbgUnU2fBExTBdRzYE",
    ),
    (
        # БЛЯ+ поймает "бля", "бляя", "бляяя" и т.д. с любым количеством "я"
        re.compile(r"\b(БЛЯ+|ПОХУЙ)\b", re.IGNORECASE),
        "CAACAgIAAxkBAAEPS5hotqUZNsrrsx8WlQlzWPjnaHjLPQACG3AAAm_uiUmEdD2ogYEErzYE",
    ),
    (
        re.compile(r"^(НЕ НАДО )?ЛЯ[- ]?ЛЯ[?!.]*$|^ЛЯ[?!.]*$", re.IGNORECASE),
        "CAACAgIAAxkBAAEQ64tp3gXXoz2oJ_qJUrtmp9amorXD5AAC_oAAAgT-uEk0u4r1o8jv9jsE",
    ),
    (
        # Учтены кириллическая и латинская "ОК"
        re.compile(r"\b(ПОНЯЛ|СПАСИБО|СПС|ОК|OK|ЛАДНО)\b", re.IGNORECASE),
        "CAACAgIAAxkBAAEPS7hottJEkom7VfAX74BmWetutURZOQACG3kAAiSmeEq7cAjNgXjLAAE2BA",
    ),
    (
        re.compile(r"^(ДА )?АЛ[ЕЁ][?!.]*$", re.IGNORECASE),
        "CAACAgIAAxkBAAERLWBp_MdUTBbn-KDbrRciaJ0PSaV_ZAACcisAAvQQuUulOXaMmbKbnzsE",
    ),
    (
        # Дефис сделан опциональным [- ]?, чтобы ловить "гдето", "где-то" и "где то"
        re.compile(r"\b(ТАМ|ГДЕ([- ]?(НИБУДЬ|ТО|ЛИБО))?|ЗДЕСЬ)\b", re.IGNORECASE),
        "CAACAgIAAxkBAAERLfBp_ag9TrsUDI_3Zn8GHe3x3Ue6pAAC56AAA77oSwmT-k8QqHufOwQ",
    ),
    (
    re.compile(r"\b(CЕЙЧАС|ЩА(С)?)\b", re.IGNORECASE),
        "CAACAgIAAxkBAAESVL9rGqIW6zRdixPpBvoPbqLd6sqASAACnKwAAr2iQEuzO75lurW_Kj0E",
    ),
]


@stikrouter.message(F.text)
async def handle_stickers(message: Message):
    for pattern, sticker_id in STICKER_RULES:
        if pattern.search(message.text):
            await message.answer_sticker(sticker_id)
            break  # Останавливаемся после первого совпадения, чтобы не спамить стикерами
