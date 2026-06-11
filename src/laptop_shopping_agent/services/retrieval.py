from typing import Protocol


class Retriever(Protocol):
    async def search(self, query: str) -> list[dict[str, object]]: ...

