from notifications.base_notifier import NotifierBase
from notifications.telegram_client import TelegramClient


class TelegramNotifier(NotifierBase):
    def __init__(self, telegram_client: TelegramClient) -> None:
        self.telegram_client = telegram_client

    def notify(self, message: str) -> None:
        self.telegram_client.send_message(message)
