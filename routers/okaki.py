from aiogram import Router, Bot, F
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, Sticker, ReplyParameters

okakirouter = Router()

@okakirouter.message(F.text.lower() == "окак")
async def okak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPGIxolRxT-oXwYhBSRi1pAAFw4rLnifsAAvZxAAKiHXFKoi58wM6qJVY2BA', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPGIxolRxT-oXwYhBSRi1pAAFw4rLnifsAAvZxAAKiHXFKoi58wM6qJVY2BA')

@okakirouter.message(F.text.lower() == "это как")
async def itkak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIHdomcEprD5Pi2QhCnQFlw3kXKKzwwAC22wAApzfcUpEnZhHjqijHTYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIHdomcEprD5Pi2QhCnQFlw3kXKKzwwAC22wAApzfcUpEnZhHjqijHTYE') 

@okakirouter.message(F.text.lower() == "итак")
async def itak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIxomcM97o8fcW4Q-7xifY5RG3456gACjXEAAtDd4Eovh_m5tFwE0jYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIxomcM97o8fcW4Q-7xifY5RG3456gACjXEAAtDd4Eovh_m5tFwE0jYE')

@okakirouter.message(F.text.lower() == "как-то так")
async def kaktotak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIBomcJi-ef7T9_zw8gtEyR994OXqgACX4EAAuOKeEpSeEAb9ijxyjYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIBomcJi-ef7T9_zw8gtEyR994OXqgACX4EAAuOKeEpSeEAb9ijxyjYE')

@okakirouter.message(F.text.lower().in_(["вон оно как", "вот оно как"]))
async def vononokak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIINomcKCASN4Y4mXz8rWtbLhmu8z2wACYGYAAtmlgUrWFmJhRNlY6DYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIINomcKCASN4Y4mXz8rWtbLhmu8z2wACYGYAAtmlgUrWFmJhRNlY6DYE')

@okakirouter.message(F.text.lower() == "огадэм")
async def ogadem(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIZomcK-Nqh63dlYLTTNpa63j8QuEwACGHYAAu75eUr26VuzyhGhITYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIZomcK-Nqh63dlYLTTNpa63j8QuEwACGHYAAu75eUr26VuzyhGhITYE')

@okakirouter.message(F.text.lower() == "а чё так")
async def achetak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIhomcLeNVqVrJlWtk2d3x5ywKdQngACtXUAAql0gEoNkpVoJxuKiDYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIhomcLeNVqVrJlWtk2d3x5ywKdQngACtXUAAql0gEoNkpVoJxuKiDYE')

@okakirouter.message(F.text.lower().contains("кутак"))
async def kutak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIpomcL_a1un05Kig0porS_og6L9dQACOnIAAlEYiEqVBMao6Cqd4zYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIIpomcL_a1un05Kig0porS_og6L9dQACOnIAAlEYiEqVBMao6Cqd4zYE')

@okakirouter.message(F.text.lower() == "какао")
async def kakao(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPII5omcOJl-iWJOrPEGchxlmZy3fnqwACj3cAAgHk4UqY_5dGl-EnWTYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPII5omcOJl-iWJOrPEGchxlmZy3fnqwACj3cAAgHk4UqY_5dGl-EnWTYE')

@okakirouter.message(F.text.lower() == "эвоно как")
async def evonokak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIJVomcPLDokrbAfHdD_mKVID1FfFcgACdnMAAmMTeEr27qc7O0FwNDYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIJVomcPLDokrbAfHdD_mKVID1FfFcgACdnMAAmMTeEr27qc7O0FwNDYE')

@okakirouter.message(F.text.lower() == "как так то")
async def kaktak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIJdomcPoOyQZrPtR7qof7yx_3GstnAACgXUAAs0TeUoAATuAM5Q-mZQ2BA', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIJdomcPoOyQZrPtR7qof7yx_3GstnAACgXUAAs0TeUoAATuAM5Q-mZQ2BA')

@okakirouter.message(F.text.lower() == "но как")
async def nokak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIJlomcQwxOqPyAQXyhlFJY5Ab0IsnwACS24AAgz4iUpdkoHiMVwNrDYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIJlomcQwxOqPyAQXyhlFJY5Ab0IsnwACS24AAgz4iUpdkoHiMVwNrDYE')

@okakirouter.message(F.text.lower() == "вот так")
async def votak(message: Message, bot: Bot):
    if message.reply_to_message != None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIJtomcRXJMsD3GjtaMtDCJ3bkejt8wACrnwAAnhGeUrNHaZEpwUtQjYE', reply_parameters=ReplyParameters(message_id=message.reply_to_message.message_id))
    elif message.reply_to_message == None:
        await bot.send_sticker(message.chat.id, 'CAACAgIAAxkBAAEPIJtomcRXJMsD3GjtaMtDCJ3bkejt8wACrnwAAnhGeUrNHaZEpwUtQjYE')
