from enum import StrEnum


class InferenceRouterRoutingPinScope(StrEnum):
    CONVERSATION = "conversation"
    NODE = "node"
    TURN = "turn"

    def __str__(self) -> str:
        return str(self.value)
