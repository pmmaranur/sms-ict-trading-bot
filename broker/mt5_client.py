import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


try:
    import MetaTrader5 as mt5
except ImportError as exc:
    raise ImportError(
        "MetaTrader5 package is required. Install with `pip install MetaTrader5`"
    ) from exc


@dataclass
class MT5Settings:
    login: int
    password: str
    server: str
    symbol: str
    lot_size: float = 0.01


class MT5Client:
    def __init__(self, settings: MT5Settings) -> None:
        self.settings = settings
        self.connected = False

    def connect(self) -> None:
        logger.info("Initializing MetaTrader 5 connection to %s", self.settings.server)
        initialized = mt5.initialize(
            login=self.settings.login,
            password=self.settings.password,
            server=self.settings.server,
        )
        if not initialized:
            error = mt5.last_error()
            logger.error("MT5 initialize failed: %s", error)
            raise ConnectionError(f"MT5 initialize failed: {error}")

        account_info = mt5.account_info()
        if account_info is None:
            error = mt5.last_error()
            logger.error("MT5 account info failed: %s", error)
            self.disconnect()
            raise ConnectionError(f"Failed to retrieve MT5 account info: {error}")

        logger.info(
            "Connected to MT5 account %s on server %s",
            account_info.login,
            account_info.server,
        )

        if not mt5.symbol_select(self.settings.symbol, True):
            logger.warning("Symbol %s not selected in Market Watch, attempting to add", self.settings.symbol)
            if not mt5.symbol_select(self.settings.symbol, True):
                self.disconnect()
                raise ValueError(f"Failed to select symbol {self.settings.symbol} in MT5")

        self.connected = True

    def disconnect(self) -> None:
        if mt5.shutdown():
            logger.info("MetaTrader 5 shutdown completed")
        else:
            logger.warning("MetaTrader 5 shutdown returned false")
        self.connected = False

    def is_connected(self) -> bool:
        return self.connected

    def get_account_info(self):
        if not self.connected:
            raise ConnectionError("MT5 client is not connected")
        return mt5.account_info()

    def get_symbol_tick(self):
        if not self.connected:
            raise ConnectionError("MT5 client is not connected")
        tick = mt5.symbol_info_tick(self.settings.symbol)
        if tick is None:
            raise ValueError(f"Could not get tick data for symbol {self.settings.symbol}")
        return tick
