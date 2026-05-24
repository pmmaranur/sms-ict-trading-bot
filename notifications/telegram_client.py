import logging
from dataclasses import dataclass
import requests

logger = logging.getLogger(__name__)


@dataclass
class TelegramSettings:
    bot_token: str
    chat_id: str


class TelegramClient:
    def __init__(self, settings: TelegramSettings) -> None:
        self.settings = settings
        self.base_url = f"https://api.telegram.org/bot{self.settings.bot_token}"

    def send_message(self, message: str) -> None:
        logger.info("Sending Telegram message")
        payload = {
            "chat_id": self.settings.chat_id,
            "text": message,
            "parse_mode": "MarkdownV2",
        }
        response = requests.post(f"{self.base_url}/sendMessage", json=payload, timeout=10)
        if not response.ok:
            logger.error("Telegram API error: %s", response.text)
            response.raise_for_status()
