"""Бенчмарки для АВЛ-дерева (модуль timeit).

Бенчмарк 1: вставка N автомобилей со случайными стоимостями.
Бенчмарк 2: N проверок вхождения по ключу (оператор `in`, O(log n)).
"""

import random
import timeit
from typing import Callable, List

from avl_tree import AVLTree
from car import Car


def _make_cars(n: int) -> List[Car]:
    """Сгенерировать n автомобилей со случайными стоимостями."""
    return [
        Car(f"Brand{i}", f"VIN{i:07d}", 2.0, float(random.randint(1, 10 * n)), 180.0)
        for i in range(n)
    ]


def benchmark_insert(n: int) -> float:
    """Измеряем время вставки n автомобилей в дерево."""
    cars = _make_cars(n)

    def run() -> None:
        tree = AVLTree()
        for car in cars:
            tree.insert(car)

    return timeit.timeit(run, number=1)


def benchmark_contains(n: int) -> float:
    """Измеряем время n проверок вхождения по стоимости (O(log n) каждая)."""
    cars = _make_cars(n)
    tree = AVLTree()
    for car in cars:
        tree.insert(car)
    keys = [car.price for car in cars]

    def run() -> None:
        for key in keys:
            _ = key in tree

    return timeit.timeit(run, number=1)


def _report(title: str, fn: Callable[[int], float], n: int) -> None:
    seconds = fn(n)
    print(f"{title} (N={n}): {seconds:.6f} c")


if __name__ == "__main__":
    print("=== Бенчмарки: АВЛ-дерево ===")
    _report("insert", benchmark_insert, 20_000)
    _report("contains (in)", benchmark_contains, 20_000)
