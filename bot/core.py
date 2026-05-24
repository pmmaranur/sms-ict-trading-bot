import logging
from bot.config import BotConfig
from broker.mt5_client import MT5Client
from broker.order_manager import OrderManager
from notifications.notification_manager import NotificationManager
from notifications.telegram_client import TelegramClient, TelegramSettings
from notifications.telegram_notifier import TelegramNotifier
from sms.sms_client import SmsClient
from sms.notifier import SmsNotifier
from utils.logger import configure_logging


logger = logging.getLogger(__name__)


class TradingBot:
    def __init__(self, config: BotConfig) -> None:
        configure_logging(config.logging_level)
        self.config = config
        self.mt5 = MT5Client(config.mt5)

        self.sms_client = SmsClient(config.sms)
        sms_notifier = SmsNotifier(self.sms_client)

        notifiers = [sms_notifier]
        if config.telegram.bot_token and config.telegram.chat_id:
            telegram_client = TelegramClient(TelegramSettings(
                bot_token=config.telegram.bot_token,
                chat_id=config.telegram.chat_id,
            ))
            telegram_notifier = TelegramNotifier(telegram_client)
            notifiers.append(telegram_notifier)

        self.notifier = NotificationManager(notifiers)
        self.order_manager = OrderManager(self.mt5, config, self.notifier)

    def run(self) -> None:
        logger.info("Starting trading bot")
        self.mt5.connect()
        self.notifier.notify("Trading bot started")
        try:
            self.order_manager.initialize()
            self.main_loop()
        finally:
            self.mt5.disconnect()
            logger.info("Trading bot stopped")

    def main_loop(self) -> None:
        logger.info("Entering main loop")
        # Placeholder for the live execution loop and future strategy integration.
        pass
