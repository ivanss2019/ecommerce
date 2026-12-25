# Интернет-магазин

Отдельный учебный проект для домашних заданий 14.1, 14.2, 15.1, 16.1, 16.2 и 17.1.

## Установка

Требуется Python 3.9 или новее и Poetry.

```bash
poetry install --with lint,test
poetry run python main.py
```

Пример `main.py` — проверочный код задания 17.1: попытка создать товар с нулевым количеством и средняя цена в обычной и пустой категориях.

## Возможности

- `Product`: название, описание, цена, остаток; приватная цена, геттер и сеттер, проверка положительной цены и подтверждение снижения.
- `Product.__str__()`: строка «Название, 80 руб. Остаток: 15 шт.».
- `Product.__add__()`: `a + b` возвращает полную стоимость остатков обоих товаров (`цена × количество` для каждого); сложить можно только товары одного класса (проверка через `type()`), иначе `TypeError`: смартфон + трава, базовый `Product` + смартфон и сложение с не-`Product` недопустимы.
- `Smartphone` (наследник `Product`): добавляет `efficiency` (производительность), `model`, `memory` (встроенная память), `color`. Модуль `src/smartphone.py`.
- `LawnGrass` (наследник `Product`): добавляет `country`, `germination_period` (срок прорастания), `color`. Модуль `src/lawn_grass.py`.
- `Product.new_product()`: создание из словаря; необязательный список для объединения дубликатов по имени с суммированием остатков и выбором максимальной цены.
- `Category`: название, описание, приватный список товаров; общие счётчики категорий и товарных позиций, `add_product()` (принимает только `Product` и его наследников, проверка через `isinstance`, иначе `TypeError`), строковое представление товаров через `products`.
- `BaseProduct` (`src/base_product.py`): абстрактный базовый класс продуктов.
- `InitPrintMixin` (`src/mixins.py`): печатает класс и параметры при создании продукта.
- `BaseEntity` (`src/base_entity.py`): общий абстрактный класс для `Category` и `Order`.
- `Order` (`src/order.py`): один товар, количество, итоговая стоимость на момент покупки.
- Товар с нулевым количеством создать нельзя: `ValueError`.
- `Category.middle_price()`: средняя цена товаров категории, для пустой категории — 0.
- `ZeroQuantityError` (`src/exceptions.py`): товар с нулевым остатком не добавляется в `Category` и `Order`.
- `Category.__str__()`: строка «Название, количество продуктов: 200 шт.» — сумма остатков всех товаров категории; геттер `products` строится на `str(product)`.
- `CategoryIterator`: вспомогательный класс для перебора товаров категории в цикле `for` (`__iter__`/`__next__`); `Category.product_list` отдаёт копию списка товаров.
- `load_categories()`: загрузка JSON в объекты категорий и товаров. Пример данных: `data/products.json`.

## Проверки

```bash
poetry run black --check .
poetry run isort --check-only .
poetry run flake8 .
poetry run mypy
poetry run pytest --cov --cov-report=term-missing --cov-report=html --cov-report=xml:coverage.xml
```

Отчёт покрытия: `htmlcov/index.html` и `coverage.xml`.

## GitFlow

`main` — основная ветка, `develop` — ветка разработки; задания выполняются в `feature/*` с Pull Request в `develop`. Настройки IDE `.idea/`, виртуальное окружение и временные файлы исключены через `.gitignore`.
