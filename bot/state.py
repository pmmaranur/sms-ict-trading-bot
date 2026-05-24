from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class BotState:
    active_orders: Dict[str, Any]
    positions: Dict[str, Any]
    last_sms_command: str | None = None


    def to_dict(self) -> Dict[str, Any]:
        return {
            "active_orders": self.active_orders,
            "positions": self.positions,
            "last_sms_command": self.last_sms_command,
        }
