from typing import Protocol


class ProductProvider(Protocol):
    async def search_products(self, query: str) -> list[dict[str, object]]: ...

