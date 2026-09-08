"""Бенчмарки для односвязного списка (модуль timeit).

Бенчмарк 1: добавление N элементов через append.
Бенчмарк 2: N проверок вхождения оператором `in` (худший случай — конец).
"""

import timeit
from typing import Callable

from singly_linked_list import SinglyLinkedList


def benchmark_append(n: int) -> float:
    """Измеряем время добавления n элементов в конец списка."""

    def run() -> None:
        lst: SinglyLinkedList[int] = SinglyLinkedList()
        for i in range(n):
            lst.append(i)

    return timeit.timeit(run, number=1)


def benchmark_contains(n: int) -> float:
    """Измеряем время n проверок `in` (ищем отсутствующий элемент)."""
    lst: SinglyLinkedList[int] = SinglyLinkedList(range(n))

    def run() -> None:
        for _ in range(n):
            # -1 отсутствует -> проходим весь список (худший случай).
            _ = -1 in lst

    return timeit.timeit(run, number=1)


def _report(title: str, fn: Callable[[int], float], n: int) -> None:
    seconds = fn(n)
    print(f"{title} (N={n}): {seconds:.6f} c")


if __name__ == "__main__":
    print("=== Бенчмарки: односвязный список ===")
    _report("append", benchmark_append, 20_000)
    _report("contains (in)", benchmark_contains, 2_000)
