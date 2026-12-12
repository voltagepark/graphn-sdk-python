from enum import StrEnum


class InferenceRouterRoutingMode(StrEnum):
    BALANCE = "balance"
    COST = "cost"
    INTELLIGENCE = "intelligence"

    def __str__(self) -> str:
        return str(self.value)
