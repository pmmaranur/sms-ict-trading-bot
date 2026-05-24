import logging
from notifications.base_notifier import NotifierBase
from sms.sms_client import SmsClient

logger = logging.getLogger(__name__)


class SmsNotifier(NotifierBase):
    def __init__(self, sms_client: SmsClient) -> None:
        self.sms_client = sms_client

    def notify(self, message: str) -> None:
        logger.info("Notifying via SMS: %s", message)
        self.sms_client.send(message)
