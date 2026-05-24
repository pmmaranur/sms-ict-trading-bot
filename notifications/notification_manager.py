import logging
from typing import Sequence
from notifications.base_notifier import NotifierBase

logger = logging.getLogger(__name__)


class NotificationManager:
    def __init__(self, notifiers: Sequence[NotifierBase]) -> None:
        self.notifiers = list(notifiers)

    def notify(self, message: str) -> None:
        logger.info("Sending notification to %d channels", len(self.notifiers))
        for notifier in self.notifiers:
            try:
                notifier.notify(message)
            except Exception as exc:
                logger.exception("Notification channel failed: %s", exc)
