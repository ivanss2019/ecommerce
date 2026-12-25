"""Пользовательские исключения магазина."""


class ZeroQuantityError(ValueError):
    """Попытка добавить товар с нулевым количеством в категорию или заказ."""

    def __init__(
        self, message: str = "Нельзя добавить товар с нулевым количеством"
    ) -> None:
        super().__init__(message)
