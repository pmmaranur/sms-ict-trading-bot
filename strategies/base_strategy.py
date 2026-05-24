from abc import ABC, abstractmethod
from typing import Any


class StrategyBase(ABC):
    @abstractmethod
    def evaluate(self, market_data: dict[str, Any]) -> dict[str, Any]:
        """Return trade signals and risk settings."""
        raise NotImplementedError

    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError
