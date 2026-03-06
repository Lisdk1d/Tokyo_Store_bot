from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Annotated

from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_ignore_empty=True)

    bot_token: Annotated[str, Field(alias='BOT_TOKEN')]
    channel_username: Annotated[str, Field(alias='CHANNEL_USERNAME')]
    telethon_api_id: Annotated[int, Field(alias='TELETHON_API_ID')]
    telethon_api_hash: Annotated[str, Field(alias='TELETHON_API_HASH')]
    telethon_session: Annotated[str, Field(alias='TELETHON_SESSION')]

settings = Settings()