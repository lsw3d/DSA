"""Бенчмарки для «Массива» книг (модуль timeit).

Бенчмарк 1: быстрая сортировка по возрастанию (pages).
Бенчмарк 2: сортировка по основанию по убыванию (price).
"""

import random
import timeit
from typing import Callable, List

from book_array import Book, BookArray


def _random_books(n: int) -> List[Book]:
    """Сгенерировать n случайных книг."""
    return [
        Book(f"author{i}", "pub", random.randint(1, 2000), random.randint(0, 100000), str(i))
        for i in range(n)
    ]


def benchmark_quicksort(n: int) -> float:
    """Измеряем время быстрой сортировки массива из n книг по pages."""
    data = _random_books(n)

    def run() -> None:
        # Заново наполняем массив, чтобы каждый прогон сортировал «свежие» данные.
        arr = BookArray(list(data))
        arr.quicksort_by_pages()

    return timeit.timeit(run, number=1)


def benchmark_radix(n: int) -> float:
    """Измеряем время поразрядной сортировки массива из n книг по price."""
    data = _random_books(n)

    def run() -> None:
        arr = BookArray(list(data))
        arr.radix_sort_by_price_desc()

    return timeit.timeit(run, number=1)


def _report(title: str, fn: Callable[[int], float], n: int) -> None:
    seconds = fn(n)
    print(f"{title} (N={n}): {seconds:.6f} c")


if __name__ == "__main__":
    print("=== Бенчмарки: массив книг ===")
    _report("quicksort по pages", benchmark_quicksort, 20_000)
    _report("radix по price", benchmark_radix, 20_000)
