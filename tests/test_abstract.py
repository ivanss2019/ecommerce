"""BaseProduct, миксин InitPrintMixin, BaseEntity и Order."""

import pytest

from src.base_entity import BaseEntity
from src.base_product import BaseProduct
from src.category import Category
from src.lawn_grass import LawnGrass
from src.mixins import InitPrintMixin
from src.order import Order
from src.product import Product
from src.smartphone import Smartphone


@pytest.fixture(autouse=True)
def reset_counts(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(Category, "category_count", 0)
    monkeypatch.setattr(Category, "product_count", 0)


@pytest.fixture
def product() -> Product:
    return Product("Продукт1", "Описание продукта", 1200, 10)


@pytest.mark.parametrize("abstract", [BaseProduct, BaseEntity])
def test_abstract_class_cannot_be_created(abstract: type) -> None:
    with pytest.raises(TypeError):
        abstract()


def test_incomplete_subclass_cannot_be_created() -> None:
    class Incomplete(BaseProduct):
        pass

    with pytest.raises(TypeError):
        Incomplete()  # type: ignore[abstract]


@pytest.mark.parametrize("cls", [Product, Smartphone, LawnGrass])
def test_product_inheritance_chain(cls: type) -> None:
    assert issubclass(cls, BaseProduct)
    assert issubclass(cls, InitPrintMixin)
    assert cls.__mro__.index(InitPrintMixin) < cls.__mro__.index(BaseProduct)


def test_mixin_prints_product(capsys: pytest.CaptureFixture[str]) -> None:
    Product("Продукт1", "Описание продукта", 1200, 10)
    assert capsys.readouterr().out == (
        "Product('Продукт1', 'Описание продукта', 1200, 10)\n"
    )


def test_mixin_prints_all_smartphone_params(
    capsys: pytest.CaptureFixture[str],
) -> None:
    phone = Smartphone("S", "d", 100.0, 1, 98.2, "15", 512, "Gray")
    expected = "Smartphone('S', 'd', 100.0, 1, 98.2, '15', 512, 'Gray')"
    assert capsys.readouterr().out == expected + "\n"
    assert repr(phone) == expected


def test_mixin_prints_all_grass_params(capsys: pytest.CaptureFixture[str]) -> None:
    LawnGrass("G", "d", 500.0, 20, "Россия", "7 дней", "Зеленый")
    assert capsys.readouterr().out == (
        "LawnGrass('G', 'd', 500.0, 20, 'Россия', '7 дней', 'Зеленый')\n"
    )


def test_order(product: Product) -> None:
    order = Order(product, 3)
    assert order.product is product
    assert order.name == "Продукт1"
    assert order.description == "Описание продукта"
    assert order.quantity == order.total_quantity == 3
    assert order.total_cost == 3600
    assert str(order) == "Продукт1, 3 шт., итого: 3600 руб."


def test_order_cost_is_fixed(product: Product) -> None:
    order = Order(product, 2)
    product.price = 5000
    assert order.total_cost == 2400


def test_order_rejects_non_product() -> None:
    with pytest.raises(TypeError):
        Order("не товар", 1)  # type: ignore[arg-type]


@pytest.mark.parametrize("quantity", [0, -1])
def test_order_rejects_bad_quantity(product: Product, quantity: int) -> None:
    with pytest.raises(ValueError):
        Order(product, quantity)


def test_category_and_order_share_base(product: Product) -> None:
    category = Category("К", "Описание", [product])
    assert isinstance(category, BaseEntity)
    assert isinstance(Order(product, 1), BaseEntity)
    assert category.total_quantity == 10
