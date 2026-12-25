"""Заказ одного товара."""

from src.base_entity import BaseEntity
from src.exceptions import ZeroQuantityError
from src.product import Product


class Order(BaseEntity):
    """Ссылка на товар, купленное количество и итоговая стоимость."""

    def __init__(self, product: Product, quantity: int) -> None:
        try:
            if not isinstance(product, Product):
                raise TypeError("В заказе может быть только Product или его наследник")
            if quantity == 0 or product.quantity == 0:
                raise ZeroQuantityError()
            if quantity < 0:
                raise ValueError("Количество должно быть положительным")
            super().__init__(product.name, product.description)
            self.product = product
            self.quantity = quantity
            # Стоимость фиксируется в момент покупки.
            self.total_cost = product.price * quantity
        except ZeroQuantityError as error:
            print(error)
            raise  # заказ без товара не должен существовать
        else:
            print("Товар добавлен")
        finally:
            print("Обработка добавления товара завершена")

    @property
    def total_quantity(self) -> int:
        return self.quantity

    def __str__(self) -> str:
        return f"{self.name}, {self.quantity} шт., итого: {self.total_cost} руб."
