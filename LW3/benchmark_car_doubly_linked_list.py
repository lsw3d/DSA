"""Бенчмарки для двусвязного списка машин (модуль timeit).

Бенчмарк 1: сортировка вставками по возрастанию (VIN).
Бенчмарк 2: сортировка пузырьком по убыванию (average_speed).

Обе сортировки квадратичные O(n^2), поэтому N берём умеренным.
"""

import random
import timeit
from typing import Callable, List

from car_doubly_linked_list import Car, CarDoublyLinkedList


def _random_cars(n: int) -> List[Car]:
    """Сгенерировать n случайных машин."""
    return [
        Car(
            f"brand{i}",
            f"VIN{random.randint(0, 10 ** 9):09d}",
            round(random.uniform(1.0, 4.0), 1),
            random.randint(500_000, 5_000_000),
            round(random.uniform(140.0, 260.0), 1),
        )
        for i in range(n)
    ]


def benchmark_insertion(n: int) -> float:
    """Измеряем время сортировки вставками списка из n машин по VIN."""
    data = _random_cars(n)

    def run() -> None:
        lst = CarDoublyLinkedList(list(data))
        lst.sort_vin_insertion()

    return timeit.timeit(run, number=1)


def benchmark_bubble(n: int) -> float:
    """Измеряем время сортировки пузырьком списка из n машин по скорости."""
    data = _random_cars(n)

    def run() -> None:
        lst = CarDoublyLinkedList(list(data))
        lst.sort_speed_bubble()

    return timeit.timeit(run, number=1)


def _report(title: str, fn: Callable[[int], float], n: int) -> None:
    seconds = fn(n)
    print(f"{title} (N={n}): {seconds:.6f} c")


if __name__ == "__main__":
    print("=== Бенчмарки: двусвязный список машин ===")
    _report("insertion по VIN", benchmark_insertion, 1_500)
    _report("bubble по average_speed", benchmark_bubble, 1_500)
