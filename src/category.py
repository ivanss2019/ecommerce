"""Категории товаров с приватным списком, общими счётчиками и итератором."""

from typing import ClassVar, List

from src.base_entity import BaseEntity
from src.exceptions import ZeroQuantityError
from src.product import Product


class Category(BaseEntity):
    """Добавляет товары через метод, предоставляет строку для просмотра."""

    category_count: ClassVar[int] = 0
    product_count: ClassVar[int] = 0

    def __init__(self, name: str, description: str, products: List[Product]) -> None:
        super().__init__(name, description)
        self.__products = list(products)
        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Добавляет Product или его наследника и обновляет счётчик позиций.

        Товар с нулевым остатком не добавляется: выводится сообщение
        ZeroQuantityError. Для постороннего объекта поднимается TypeError.
        Сообщение о завершении обработки выводится при любом исходе.
        """
        try:
            if not isinstance(product, Product):
                raise TypeError(
                    "В категорию можно добавить только Product или его наследника"
                )
            if product.quantity == 0:
                raise ZeroQuantityError()
        except ZeroQuantityError as error:
            print(error)
        else:
            self.__products.append(product)
            Category.product_count += 1
            print("Товар добавлен")
        finally:
            print("Обработка добавления товара завершена")

    def middle_price(self) -> float:
        """Средняя цена товаров категории без учёта остатков, для пустой — 0."""
        try:
            return sum(product.price for product in self.__products) / len(
                self.__products
            )
        except ZeroDivisionError:
            return 0

    @property
    def products(self) -> str:
        """Возвращает по одной строке на товар; пустая категория — пустая строка."""
        return "".join(f"{product}\n" for product in self.__products)

    @property
    def product_list(self) -> List[Product]:
        """Возвращает копию списка товаров; изменение копии категорию не меняет."""
        return list(self.__products)

    def __str__(self) -> str:
        """Строка вида «Название, количество продуктов: 200 шт.» (сумма остатков)."""
        return f"{self.name}, количество продуктов: {self.total_quantity} шт."

    @property
    def total_quantity(self) -> int:
        """Сумма остатков всех товаров категории."""
        return sum(product.quantity for product in self.__products)


class CategoryIterator:
    """Перебирает товары одной категории, например в цикле for."""

    def __init__(self, category: Category) -> None:
        self.category = category
        self._items = category.product_list
        self._index = 0

    def __iter__(self) -> "CategoryIterator":
        """Начинает перебор заново по актуальному списку товаров категории."""
        self._items = self.category.product_list
        self._index = 0
        return self

    def __next__(self) -> Product:
        """Возвращает очередной товар; по окончании поднимает StopIteration."""
        if self._index >= len(self._items):
            raise StopIteration
        product = self._items[self._index]
        self._index += 1
        return product
