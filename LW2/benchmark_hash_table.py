"""Бенчмарки для хеш-таблицы (модуль timeit).

Бенчмарк 1: вставка N пар (ключ, значение).
Бенчмарк 2: N операций чтения по ключу через __getitem__.
"""

import timeit
from typing import Callable

from hash_table import HashTable


def benchmark_insert(n: int) -> float:
    """Измеряем время вставки n пар в хеш-таблицу."""

    def run() -> None:
        table: HashTable[int, int] = HashTable()
        for i in range(n):
            table[i] = i

    return timeit.timeit(run, number=1)


def benchmark_lookup(n: int) -> float:
    """Измеряем время n операций чтения по существующим ключам."""
    table: HashTable[int, int] = HashTable()
    for i in range(n):
        table[i] = i

    def run() -> None:
        for i in range(n):
            _ = table[i]

    return timeit.timeit(run, number=1)


def _report(title: str, fn: Callable[[int], float], n: int) -> None:
    seconds = fn(n)
    print(f"{title} (N={n}): {seconds:.6f} c")


if __name__ == "__main__":
    # N меньше, чем у списка: без resize при фиксированной вместимости
    # цепочки удлиняются, поэтому держим объём умеренным.
    print("=== Бенчмарки: хеш-таблица ===")
    _report("insert", benchmark_insert, 5_000)
    _report("lookup (__getitem__)", benchmark_lookup, 5_000)
