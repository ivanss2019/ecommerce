"""Нулевое количество, средняя цена и ZeroQuantityError."""

import pytest

from src.category import Category
from src.exceptions import ZeroQuantityError
from src.lawn_grass import LawnGrass
from src.order import Order
from src.product import Product
from src.smartphone import Smartphone

DONE = "Обработка добавления товара завершена"


@pytest.fixture(autouse=True)
def reset_counts(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(Category, "category_count", 0)
    monkeypatch.setattr(Category, "product_count", 0)


@pytest.fixture
def product() -> Product:
    return Product("Товар", "Описание", 100, 5)


@pytest.fixture
def sold_out() -> Product:
    item = Product("Нет в наличии", "", 100, 1)
    item.quantity = 0
    return item


@pytest.mark.parametrize(
    "cls, extra",
    [
        (Product, ()),
        (Smartphone, (1.0, "m", 1, "c")),
        (LawnGrass, ("Россия", "7 дней", "Зеленый")),
    ],
)
def test_zero_quantity_is_rejected(cls: type, extra: tuple) -> None:
    with pytest.raises(
        ValueError, match="^Товар с нулевым количеством не может быть добавлен$"
    ):
        cls("a", "b", 1.0, 0, *extra)


def test_middle_price_ignores_quantity() -> None:
    category = Category("К", "", [Product("a", "", 100, 1), Product("b", "", 200, 50)])
    assert category.middle_price() == 150


def test_middle_price_of_empty_category() -> None:
    assert Category("Пустая", "", []).middle_price() == 0


def test_add_product_success_messages(
    product: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    category = Category("К", "", [])
    capsys.readouterr()
    category.add_product(product)
    assert capsys.readouterr().out == f"Товар добавлен\n{DONE}\n"
    assert category.product_list == [product]


def test_add_product_zero_quantity(
    sold_out: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    category = Category("К", "", [])
    capsys.readouterr()
    category.add_product(sold_out)
    assert capsys.readouterr().out == (
        f"Нельзя добавить товар с нулевым количеством\n{DONE}\n"
    )
    assert category.product_list == []
    assert Category.product_count == 0


def test_add_product_wrong_type_still_finishes(
    capsys: pytest.CaptureFixture[str],
) -> None:
    with pytest.raises(TypeError):
        Category("К", "", []).add_product("x")  # type: ignore[arg-type]
    assert capsys.readouterr().out == f"{DONE}\n"


def test_order_success_messages(
    product: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    capsys.readouterr()
    Order(product, 2)
    assert capsys.readouterr().out == f"Товар добавлен\n{DONE}\n"


def test_order_zero_quantity(
    product: Product, sold_out: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    capsys.readouterr()
    for item, quantity in ((product, 0), (sold_out, 1)):
        with pytest.raises(ZeroQuantityError):
            Order(item, quantity)
        assert capsys.readouterr().out == (
            f"Нельзя добавить товар с нулевым количеством\n{DONE}\n"
        )
