import logging
from bot.core import TradingBot
from bot.config import load_config

logger = logging.getLogger(__name__)


def main() -> None:
    config = load_config()
    bot = TradingBot(config)
    bot.run()


if __name__ == "__main__":
    main()
