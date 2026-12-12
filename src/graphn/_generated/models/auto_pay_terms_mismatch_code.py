from enum import StrEnum


class AutoPayTermsMismatchCode(StrEnum):
    TERMS_VERSION_MISMATCH = "TERMS_VERSION_MISMATCH"

    def __str__(self) -> str:
        return str(self.value)
