from typing import Protocol


class ModelGateway(Protocol):
    async def invoke(self, messages: list[dict[str, str]]) -> str: ...

