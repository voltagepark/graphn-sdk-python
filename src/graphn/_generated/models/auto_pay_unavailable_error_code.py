from enum import StrEnum


class AutoPayUnavailableErrorCode(StrEnum):
    AUTO_PAY_UNAVAILABLE = "AUTO_PAY_UNAVAILABLE"

    def __str__(self) -> str:
        return str(self.value)
