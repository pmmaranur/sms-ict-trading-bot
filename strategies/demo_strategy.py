from strategies.base_strategy import StrategyBase
from typing import Any


class DemoStrategy(StrategyBase):
    def name(self) -> str:
        return "demo"

    def evaluate(self, market_data: dict[str, Any]) -> dict[str, Any]:
        # Example placeholder: no signal, only structure for future implementation.
        return {
            "symbol": market_data.get("symbol", ""),
            "signal": "hold",
            "volume": 0.0,
            "sl": None,
            "tp": None,
        }
