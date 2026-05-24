import logging
from typing import Any
from bot.config import BotConfig
from broker.mt5_client import MT5Client
from notifications.notification_manager import NotificationManager

logger = logging.getLogger(__name__)


class OrderManager:
    def __init__(self, mt5_client: MT5Client, config: BotConfig, notifier: NotificationManager | None = None) -> None:
        self.mt5_client = mt5_client
        self.config = config
        self.notifier = notifier
        self.active_orders: dict[str, Any] = {}

    def _notify(self, message: str) -> None:
        if self.notifier:
            self.notifier.notify(message)

    def initialize(self) -> None:
        logger.info("Initializing order manager")
        self._notify("Order manager initialized")
        # TODO: load existing positions and orders from MT5

    def create_order(self, symbol: str, volume: float, direction: str, sl: float | None, tp: float | None) -> dict:
        logger.info("Creating order for %s", symbol)
        order = {
            "symbol": symbol,
            "volume": volume,
            "direction": direction,
            "sl": sl,
            "tp": tp,
        }
        self.active_orders[symbol] = order
        self._notify(
            f"Order created: {direction} {symbol} volume={volume} SL={sl} TP={tp}"
        )
        return order

    def reset_sl_tp(self, symbol: str, sl: float, tp: float) -> None:
        logger.info("Resetting SL/TP for %s", symbol)
        self._notify(f"SL/TP reset for {symbol}: SL={sl} TP={tp}")
        # TODO: update SL/TP values on active orders
