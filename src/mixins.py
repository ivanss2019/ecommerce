"""Миксины для классов магазина."""

from typing import Any, Tuple


class InitPrintMixin:
    """Печатает класс и параметры созданного объекта."""

    def __init__(self) -> None:
        super().__init__()
        print(repr(self))

    def _init_params(self) -> Tuple[Any, ...]:
        """Параметры конструктора в порядке их передачи."""
        return ()

    def __repr__(self) -> str:
        params = ", ".join(repr(value) for value in self._init_params())
        return f"{type(self).__name__}({params})"
