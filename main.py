from dotenv import load_dotenv
import os
from telethon import TelegramClient, events
from telethon.errors import MediaCaptionTooLongError
import logging


load_dotenv()
API_ID = os.getenv('API_ID')
API_HASH = os.getenv('API_HASH')
TARGET_CHANNEL = os.getenv('TARGET_CHANNEL')
SOURCE_CHANNELS = os.getenv('SOURCE_CHANNELS').split(',')

client = TelegramClient('session_folder/test_session', API_ID, API_HASH)

@client.on(events.Album(chats = SOURCE_CHANNELS))
async def hendler_album(event):
    chat = await event.get_chat()
    message_text = event.messages[0]
    new_text = f'{(message_text.message or "")}\n\nИсточник: @{chat.username}'

    try:
        await client.send_message(TARGET_CHANNEL, new_text, file = event.messages, formatting_entities = message_text.entities, parse_mode = 'html')
    except MediaCaptionTooLongError:
        for_reply = await client.send_file(TARGET_CHANNEL, file = event.messages)
        await client.send_message(TARGET_CHANNEL, new_text, formatting_entities = message_text.entities, parse_mode = 'html', reply_to = for_reply[0].id)
    
@client.on(events.NewMessage(chats = SOURCE_CHANNELS))
async def hendler_single_message(event):
    if event.grouped_id is None:
        await client.forward_messages(TARGET_CHANNEL, event.message)

try:
    logging.basicConfig(format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s', level = logging.INFO)
    with client:
        client.run_until_disconnected()
except KeyboardInterrupt:
    print('\n\nЗАВЕРШЕНИЕ ПРОГРАММЫ\n')
except Exception as e:
    print(f'\n\nОШИБКА ТАКАЯ ----> {e}\n')
finally:
    client.disconnect()