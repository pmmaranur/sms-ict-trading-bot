from typing import Literal


Command = Literal["START", "STOP", "STATUS", "CLOSE_ALL", "UNKNOWN"]


def parse_sms_command(text: str) -> Command:
    content = text.strip().upper()
    if content == "START":
        return "START"
    if content == "STOP":
        return "STOP"
    if content == "STATUS":
        return "STATUS"
    if content in {"CLOSE ALL", "CLOSE_ALL", "CLOSEALL"}:
        return "CLOSE_ALL"
    return "UNKNOWN"
