from telethon import TelegramClient
from telethon.sessions import StringSession
from config.config import settings

async def main():
    async with TelegramClient(settings.telethon_session, settings.telethon_api_id, settings.telethon_api_hash) as client:
        await client.start()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())