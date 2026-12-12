from enum import StrEnum


class AdminBillingStateBillingMode(StrEnum):
    INVOICE = "invoice"
    PREPAID = "prepaid"
    VALUE_0 = ""

    def __str__(self) -> str:
        return str(self.value)
