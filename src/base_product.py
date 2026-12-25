"""Абстрактный базовый класс всех продуктов."""

from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseProduct(ABC):
    """Задаёт общий интерфейс, который обязан реализовать каждый продукт."""

    name: str
    description: str
    quantity: int

    @property
    @abstractmethod
    def price(self) -> float:
        """Цена товара."""

    @price.setter
    @abstractmethod
    def price(self, value: float) -> None:
        """Изменение цены."""

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление для пользователя."""

    @abstractmethod
    def __add__(self, other: Any) -> float:
        """Суммарная стоимость остатков двух товаров."""

    @classmethod
    @abstractmethod
    def new_product(cls, data: Dict[str, Any]) -> "BaseProduct":
        """Создание товара из словаря."""
