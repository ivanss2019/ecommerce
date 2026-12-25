"""Трава газонная — наследник Product со сведениями о производителе."""

from typing import Any, Tuple

from src.product import Product


class LawnGrass(Product):
    """Товар «Трава газонная»: страна, срок прорастания и цвет."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        self.country = country
        self.germination_period = germination_period
        self.color = color
        super().__init__(name, description, price, quantity)

    def _init_params(self) -> Tuple[Any, ...]:
        return super()._init_params() + (
            self.country,
            self.germination_period,
            self.color,
        )
