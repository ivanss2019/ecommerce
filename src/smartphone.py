"""Смартфон — наследник Product с техническими характеристиками."""

from typing import Any, Tuple

from src.product import Product


class Smartphone(Product):
    """Товар «Смартфон»: производительность, модель, память и цвет."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
        super().__init__(name, description, price, quantity)

    def _init_params(self) -> Tuple[Any, ...]:
        return super()._init_params() + (
            self.efficiency,
            self.model,
            self.memory,
            self.color,
        )
