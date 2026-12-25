"""Общий абстрактный класс для категории и заказа."""

from abc import ABC, abstractmethod


class BaseEntity(ABC):
    """Название, описание, количество товара и строковое представление."""

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description

    @property
    @abstractmethod
    def total_quantity(self) -> int:
        """Количество единиц товара."""

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление для пользователя."""
