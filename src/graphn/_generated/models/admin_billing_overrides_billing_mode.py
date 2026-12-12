from enum import StrEnum


class AdminBillingOverridesBillingMode(StrEnum):
    INVOICE = "invoice"
    PREPAID = "prepaid"

    def __str__(self) -> str:
        return str(self.value)
