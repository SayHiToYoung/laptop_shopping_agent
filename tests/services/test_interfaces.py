from typing import Protocol

from laptop_shopping_agent.services.model_gateway import ModelGateway
from laptop_shopping_agent.services.product_provider import ProductProvider
from laptop_shopping_agent.services.retrieval import Retriever


def test_service_boundaries_are_protocols() -> None:
    assert issubclass(ModelGateway, Protocol)
    assert issubclass(ProductProvider, Protocol)
    assert issubclass(Retriever, Protocol)
