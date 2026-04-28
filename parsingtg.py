from telethon import TelegramClient, events
from bdconfig import api_id, api_hash
import time
import random


client = TelegramClient('pars', api_id, api_hash)
chat = -1002455226402


async def parsing():
    ids_list = []
    async for message in client.iter_messages(chat):
        ids_list.append(message.id)
    print(ids_list)
    with open('anekdotlist.txt', 'a') as f:
        f.write(str(ids_list))


with client:
    client.loop.run_until_complete(parsing())


