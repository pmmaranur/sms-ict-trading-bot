from dataclasses import dataclass
from typing import Any


@dataclass
class MT5Settings:
    login: int
    password: str
    server: str
    symbol: str
    lot_size: float = 0.01


@dataclass
class SmsSettings:
    provider: str
    account_sid: str | None = None
    auth_token: str | None = None
    phone_from: str | None = None
    phone_to: str | None = None


@dataclass
class TelegramSettings:
    bot_token: str | None = None
    chat_id: str | None = None


@dataclass
class LoggingSettings:
    level: str = "INFO"


@dataclass
class BotConfig:
    mt5: MT5Settings
    sms: SmsSettings
    telegram: TelegramSettings
    logging_level: str = "INFO"

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "BotConfig":
        mt5_data = raw.get("mt5", {})
        sms_data = raw.get("sms", {})
        telegram_data = raw.get("telegram", {})
        return cls(
            mt5=MT5Settings(**mt5_data),
            sms=SmsSettings(**sms_data),
            telegram=TelegramSettings(**telegram_data),
            logging_level=raw.get("logging_level", "INFO"),
        )
