"""Задание 2. Структура данных «Двусвязный список» из машин (Car).

Реализованы два алгоритма сортировки:
- sort_vin_insertion  — сортировка ВСТАВКАМИ ПО ВОЗРАСТАНИЮ по полю «VIN»;
- sort_speed_bubble   — сортировка ПУЗЫРЬКОМ ПО УБЫВАНИЮ по полю
  «средняя скорость».

Сортировки переставляют ЗНАЧЕНИЯ в узлах (структура связей списка не
меняется) — так алгоритмы проще и понятнее для защиты. Всё с Type Hinting.
"""

from __future__ import annotations

from typing import Iterator, List, Optional


class Car:
    """Машина: поля по заданию (марка, VIN, объём двигателя, стоимость,
    средняя скорость)."""

    __slots__ = ("brand", "vin", "engine_volume", "price", "average_speed")

    def __init__(
        self,
        brand: str,
        vin: str,
        engine_volume: float,
        price: int,
        average_speed: float,
    ) -> None:
        self.brand: str = brand
        self.vin: str = vin
        self.engine_volume: float = engine_volume
        self.price: int = price
        self.average_speed: float = average_speed

    def __repr__(self) -> str:
        return (
            f"Car(brand={self.brand!r}, vin={self.vin!r}, "
            f"speed={self.average_speed})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Car):
            return NotImplemented
        return (
            self.brand == other.brand
            and self.vin == other.vin
            and self.engine_volume == other.engine_volume
            and self.price == other.price
            and self.average_speed == other.average_speed
        )


class Node:
    """Узел двусвязного списка: значение и ссылки на соседей."""

    __slots__ = ("value", "prev", "next")

    def __init__(self, value: Car) -> None:
        self.value: Car = value
        # В двусвязном списке узел знает про ПРЕДЫДУЩИЙ и СЛЕДУЮЩИЙ элементы.
        self.prev: Optional["Node"] = None
        self.next: Optional["Node"] = None


class CarDoublyLinkedList:
    """Двусвязный список машин.

    Храним голову (_head), хвост (_tail) и размер (_size) для быстрого
    добавления в конец за O(1) и len() за O(1).
    """

    def __init__(self, cars: Optional[List[Car]] = None) -> None:
        self._head: Optional[Node] = None
        self._tail: Optional[Node] = None
        self._size: int = 0
        if cars is not None:
            for car in cars:
                self.append(car)

    # ------------------------------------------------------------------ #
    # Базовые операции
    # ------------------------------------------------------------------ #
    def append(self, car: Car) -> None:
        """Добавить машину в конец списка за O(1)."""
        node = Node(car)
        if self._tail is None:
            # Список пуст: новый узел — и голова, и хвост.
            self._head = self._tail = node
        else:
            # Прицепляем узел за хвост в обе стороны и сдвигаем хвост.
            node.prev = self._tail
            self._tail.next = node
            self._tail = node
        self._size += 1

    def _node_at(self, index: int) -> Node:
        """Вернуть узел по индексу (идём от головы вперёд по ссылкам next)."""
        if index < 0:
            index += self._size
        if index < 0 or index >= self._size:
            raise IndexError("list index out of range")
        node = self._head
        for _ in range(index):
            assert node is not None
            node = node.next
        assert node is not None
        return node

    def __len__(self) -> int:
        return self._size

    def __getitem__(self, index: int) -> Car:
        return self._node_at(index).value

    def __iter__(self) -> Iterator[Car]:
        """Перебор значений от головы к хвосту."""
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def __repr__(self) -> str:
        return f"CarDoublyLinkedList([{', '.join(repr(v) for v in self)}])"

    # ------------------------------------------------------------------ #
    # Сортировка ВСТАВКАМИ ПО ВОЗРАСТАНИЮ по полю «VIN»
    # ------------------------------------------------------------------ #
    def sort_vin_insertion(self) -> None:
        """Сортировка вставками по возрастанию строкового поля vin.

        Идём по узлам слева направо, начиная со второго. Значение текущего
        узла «вынимаем» и сдвигаем назад по уже отсортированной части, пока
        встречаем VIN больше вставляемого; затем вставляем его на место.
        Работаем с ЗНАЧЕНИЯМИ узлов, связи списка не трогаем. O(n^2).
        """
        if self._head is None:
            return

        # current — граница «неотсортированной» части (со второго элемента).
        current = self._head.next
        while current is not None:
            key = current.value  # вставляемое значение
            # walker двигается назад по отсортированной части.
            walker = current.prev
            while walker is not None and walker.value.vin > key.vin:
                # Сдвигаем большее значение на одну позицию вперёд.
                walker.next.value = walker.value
                walker = walker.prev
            # Место найдено: либо перед walker.next, либо в самое начало.
            if walker is None:
                self._head.value = key
            else:
                walker.next.value = key
            current = current.next

    # ------------------------------------------------------------------ #
    # Сортировка ПУЗЫРЬКОМ ПО УБЫВАНИЮ по полю «средняя скорость»
    # ------------------------------------------------------------------ #
    def sort_speed_bubble(self) -> None:
        """Сортировка пузырьком по убыванию поля average_speed.

        Многократно проходим по списку и меняем местами значения соседних
        узлов, если левый МЕНЬШЕ правого (тогда больший «всплывает» влево).
        Флаг swapped позволяет остановиться раньше, если за проход не было
        обменов (список уже отсортирован). O(n^2).
        """
        if self._head is None:
            return

        swapped = True
        while swapped:
            swapped = False
            node = self._head
            # Идём по парам соседних узлов до предпоследнего.
            while node is not None and node.next is not None:
                if node.value.average_speed < node.next.value.average_speed:
                    # Обмен значениями соседних узлов.
                    node.value, node.next.value = node.next.value, node.value
                    swapped = True
                node = node.next


def _demo_cars() -> CarDoublyLinkedList:
    """Демонстрационные данные: 10+ машин для проверки сортировок."""
    return CarDoublyLinkedList(
        [
            Car("Toyota",   "JT300", 2.0, 2500000, 180.0),
            Car("BMW",      "WBA10", 3.0, 4500000, 240.0),
            Car("Lada",     "XTA50", 1.6, 900000, 160.0),
            Car("Audi",     "WAU20", 2.5, 3800000, 230.0),
            Car("Kia",      "KNA70", 2.0, 2000000, 190.0),
            Car("Honda",    "JHM40", 1.8, 1800000, 200.0),
            Car("Ford",     "FMC60", 2.3, 2200000, 210.0),
            Car("Mazda",    "JM100", 2.0, 1700000, 195.0),
            Car("Nissan",   "JN800", 2.5, 2100000, 205.0),
            Car("Hyundai",  "KMH90", 2.0, 1900000, 185.0),
            Car("Mercedes", "WDB30", 3.5, 5000000, 250.0),
            Car("Renault",  "VF900", 1.5, 1300000, 170.0),
        ]
    )


if __name__ == "__main__":
    cars = _demo_cars()
    cars.sort_vin_insertion()
    print("Сортировка вставками по возрастанию (VIN):")
    for c in cars:
        print(f"  {c.vin}  {c.brand}")

    cars = _demo_cars()
    cars.sort_speed_bubble()
    print("\nСортировка пузырьком по убыванию (average_speed):")
    for c in cars:
        print(f"  {c.average_speed:>6}  {c.brand}")
