"""Тесты для односвязного списка (pytest).

Покрываем все методы: добавление, индексный доступ (get/set/del), len,
итерацию, оба варианта проверки вхождения, reverse, repr/eq и границы.
"""

import pytest

from singly_linked_list import SinglyLinkedList


def test_append_and_indexing() -> None:
    lst: SinglyLinkedList[int] = SinglyLinkedList()
    lst.append(1)
    lst.append(2)
    lst.append(3)
    assert len(lst) == 3
    # __getitem__ и отрицательные индексы
    assert lst[0] == 1
    assert lst[2] == 3
    assert lst[-1] == 3


def test_init_from_iterable_and_iter() -> None:
    lst = SinglyLinkedList([10, 20, 30])
    # __iter__ — перебор значений по порядку
    assert list(lst) == [10, 20, 30]


def test_prepend_and_insert() -> None:
    lst = SinglyLinkedList([2, 3])
    lst.prepend(1)          # [1, 2, 3]
    lst.insert(1, 15)       # вставка в середину: [1, 15, 2, 3]
    lst.insert(100, 99)     # индекс больше длины -> в конец
    assert list(lst) == [1, 15, 2, 3, 99]


def test_setitem_and_delitem() -> None:
    lst = SinglyLinkedList([1, 2, 3, 4])
    lst[1] = 20             # __setitem__
    assert lst[1] == 20
    del lst[0]              # удаление головы
    assert list(lst) == [20, 3, 4]
    del lst[-1]             # удаление хвоста
    assert list(lst) == [20, 3]
    assert len(lst) == 2


def test_membership_variant1_contains_operator() -> None:
    # Вариант 1: оператор in -> __contains__
    lst = SinglyLinkedList(["a", "b", "c"])
    assert "b" in lst
    assert "x" not in lst


def test_membership_variant2_find_and_contains() -> None:
    # Вариант 2: метод find (индекс) и обёртка contains (bool)
    lst = SinglyLinkedList([5, 7, 9])
    assert lst.find(7) == 1
    assert lst.find(42) == -1
    assert lst.contains(9) is True
    assert lst.contains(42) is False


def test_reverse() -> None:
    lst = SinglyLinkedList([1, 2, 3, 4])
    lst.reverse()
    assert list(lst) == [4, 3, 2, 1]
    # После разворота append должен корректно добавлять в новый хвост
    lst.append(0)
    assert list(lst) == [4, 3, 2, 1, 0]
    assert lst[-1] == 0


def test_repr_and_eq() -> None:
    lst = SinglyLinkedList([1, 2])
    assert repr(lst) == "SinglyLinkedList([1, 2])"
    assert lst == SinglyLinkedList([1, 2])
    assert lst != SinglyLinkedList([1, 2, 3])


def test_index_out_of_range() -> None:
    lst = SinglyLinkedList([1])
    with pytest.raises(IndexError):
        _ = lst[5]
    with pytest.raises(IndexError):
        del lst[5]
