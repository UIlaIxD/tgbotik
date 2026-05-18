from aiogram import Router, Bot, F
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, ReplyParameters

stikrouter = Router()

@stikrouter.message(F.text.upper().in_(["ЧАВО", "ЧЕВО", "ЧЕГО"]))
async def chevo(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPRMdosKBbbJbp6CeO6KFeqCKPKx8QOAACwXwAAmzbgUnU2fBExTBdRzYE'
)

@stikrouter.message(lambda message: message.text and any(word in message.text.upper() for word in ["БЛЯ", "БЛЯЯ", "БЛЯЯЯ", "ПОХУЙ"]))
async def blya(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPS5hotqUZNsrrsx8WlQlzWPjnaHjLPQACG3AAAm_uiUmEdD2ogYEErzYE')

@stikrouter.message(F.text.upper().in_(["ЛЯ-ЛЯ", "ЛЯ ЛЯ", "ЛЯ", "НЕ НАДО ЛЯ ЛЯ", "НЕ НАДО ЛЯ-ЛЯ"]))
async def lyalya(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEQ64tp3gXXoz2oJ_qJUrtmp9amorXD5AAC_oAAAgT-uEk0u4r1o8jv9jsE')

@stikrouter.message(lambda message: message.text and any(word in message.text.upper() for word in ["ПОНЯЛ", "СПАСИБО", "СПС", "ОК", "ЛАДНО"]))
async def sps(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPS7hottJEkom7VfAX74BmWetutURZOQACG3kAAiSmeEq7cAjNgXjLAAE2BA')

@stikrouter.message(F.text.upper().in_(["АЛЕ", "АЛЁ", "ДА АЛЕ", "ДА АЛЁ"]))
async def sps(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAERLWBp_MdUTBbn-KDbrRciaJ0PSaV_ZAACcisAAvQQuUulOXaMmbKbnzsE')

@stikrouter.message(lambda message: message.text and any(word in message.text.lower() for word in ["там", "где", "гденибудь", "где-нибудь", "гдето", "где-то", "гделибо", "где-либо", "здесь"]))
async def sps(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAERLfBp_ag9TrsUDI_3Zn8GHe3x3Ue6pAAC56AAA77oSwmT-k8QqHufOwQ')

