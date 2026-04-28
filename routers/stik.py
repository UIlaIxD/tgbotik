from aiogram import Router, Bot, F
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, ReplyParameters

stikrouter = Router()

@stikrouter.message(F.text.upper().in_(["ЧАВО", "ЧЕВО", "ЧЕГО"]))
async def chevo(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPRMdosKBbbJbp6CeO6KFeqCKPKx8QOAACwXwAAmzbgUnU2fBExTBdRzYE'
)

@stikrouter.message(F.text.upper().in_(["БЛЯ", "БЛЯЯ", "БЛЯЯЯ", "ПОХУЙ"]))
async def blya(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPS5hotqUZNsrrsx8WlQlzWPjnaHjLPQACG3AAAm_uiUmEdD2ogYEErzYE')

@stikrouter.message(F.text.upper().in_(["ЛЯ-ЛЯ", "ЛЯ ЛЯ", "ЛЯ", "НЕ НАДО ЛЯ ЛЯ", "НЕ НАДО ЛЯ-ЛЯ"]))
async def lyalya(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEQ64tp3gXXoz2oJ_qJUrtmp9amorXD5AAC_oAAAgT-uEk0u4r1o8jv9jsE')

@stikrouter.message(F.text.upper().in_(["ПОНЯЛ", "СПАСИБО", "СПС"]))
async def sps(message: Message, bot: Bot):
    await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPS7hottJEkom7VfAX74BmWetutURZOQACG3kAAiSmeEq7cAjNgXjLAAE2BA')




