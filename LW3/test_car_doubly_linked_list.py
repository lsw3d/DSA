"""Тесты для двусвязного списка машин (pytest).

Покрываем все методы: append/len/iter/index, сортировку вставками по
возрастанию (VIN) и сортировку пузырьком по убыванию (average_speed).
"""

import pytest

from car_doubly_linked_list import Car, CarDoublyLinkedList


def _sample() -> CarDoublyLinkedList:
    """Небольшой набор машин для тестов (VIN и скорости вперемешку)."""
    return CarDoublyLinkedList(
        [
            Car("A", "V300", 2.0, 100, 180.0),
            Car("B", "V100", 1.6, 200, 240.0),
            Car("C", "V500", 3.0, 300, 160.0),
            Car("D", "V200", 2.5, 400, 220.0),
            Car("E", "V400", 1.8, 500, 200.0),
        ]
    )


def test_append_len_iter_index() -> None:
    lst = CarDoublyLinkedList()
    lst.append(Car("A", "V1", 2.0, 100, 150.0))
    lst.append(Car("B", "V2", 2.0, 100, 160.0))
    assert len(lst) == 2               # __len__
    assert [c.brand for c in lst] == ["A", "B"]  # __iter__
    assert lst[0].vin == "V1"          # __getitem__
    assert lst[-1].vin == "V2"         # отрицательный индекс


def test_index_out_of_range() -> None:
    lst = CarDoublyLinkedList([Car("A", "V1", 2.0, 100, 150.0)])
    with pytest.raises(IndexError):
        _ = lst[5]


def test_sort_vin_insertion_ascending() -> None:
    lst = _sample()
    lst.sort_vin_insertion()
    assert [c.vin for c in lst] == ["V100", "V200", "V300", "V400", "V500"]


def test_sort_vin_empty_and_single() -> None:
    empty = CarDoublyLinkedList()
    empty.sort_vin_insertion()
    assert len(empty) == 0

    single = CarDoublyLinkedList([Car("A", "V9", 2.0, 100, 150.0)])
    single.sort_vin_insertion()
    assert [c.vin for c in single] == ["V9"]


def test_sort_speed_bubble_descending() -> None:
    lst = _sample()
    lst.sort_speed_bubble()
    assert [c.average_speed for c in lst] == [240.0, 220.0, 200.0, 180.0, 160.0]


def test_sort_moves_whole_car_objects() -> None:
    # После сортировки по VIN у первого элемента должны совпасть все поля.
    lst = _sample()
    lst.sort_vin_insertion()
    first = lst[0]
    assert isinstance(first, Car)
    assert first.vin == "V100" and first.brand == "B" and first.average_speed == 240.0


def test_sort_vin_already_sorted_stable() -> None:
    # Уже отсортированный список остаётся корректным.
    lst = CarDoublyLinkedList(
        [
            Car("A", "V1", 2.0, 100, 150.0),
            Car("B", "V2", 2.0, 100, 160.0),
            Car("C", "V3", 2.0, 100, 170.0),
        ]
    )
    lst.sort_vin_insertion()
    assert [c.vin for c in lst] == ["V1", "V2", "V3"]
