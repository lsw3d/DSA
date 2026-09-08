"""Задание 1. Структура данных «Односвязный список».

Особенности реализации:
- доступ к элементам через дандерные (магические) методы Python
  (__getitem__, __setitem__, __delitem__, __len__, __iter__, __contains__);
- два варианта проверки вхождения элемента (см. __contains__ и find/contains);
- метод reverse, меняющий порядок элементов на противоположный.
"""

from __future__ import annotations

from typing import Generic, Iterable, Iterator, Optional, TypeVar

# Обобщённый тип значения элемента списка (Type Hinting).
T = TypeVar("T")


class Node(Generic[T]):
    """Узел односвязного списка: хранит значение и ссылку на следующий узел."""

    __slots__ = ("value", "next")

    def __init__(self, value: T, next: Optional["Node[T]"] = None) -> None:
        self.value: T = value
        # В односвязном списке узел знает только про СЛЕДУЮЩИЙ элемент.
        self.next: Optional["Node[T]"] = next


class SinglyLinkedList(Generic[T]):
    """Односвязный список.

    Внутри храним ссылку на голову (_head), хвост (_tail) для быстрого append
    за O(1) и текущий размер (_size), чтобы len() работал за O(1).
    """

    def __init__(self, iterable: Optional[Iterable[T]] = None) -> None:
        self._head: Optional[Node[T]] = None
        self._tail: Optional[Node[T]] = None
        self._size: int = 0
        # Позволяем создавать список сразу из любого перебираемого объекта.
        if iterable is not None:
            for value in iterable:
                self.append(value)

    # ------------------------------------------------------------------ #
    # Методы добавления элементов
    # ------------------------------------------------------------------ #
    def append(self, value: T) -> None:
        """Добавить элемент в конец списка за O(1) (есть ссылка на хвост)."""
        node = Node(value)
        if self._tail is None:
            # Список пуст: новый узел одновременно голова и хвост.
            self._head = self._tail = node
        else:
            # Прицепляем узел за текущий хвост и сдвигаем хвост.
            self._tail.next = node
            self._tail = node
        self._size += 1

    def prepend(self, value: T) -> None:
        """Добавить элемент в начало списка за O(1)."""
        # Новый узел ссылается на старую голову и сам становится головой.
        node = Node(value, self._head)
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        """Вставить элемент перед позицией index.

        index == 0 -> в начало, index >= len -> в конец.
        """
        if index <= 0:
            self.prepend(value)
            return
        if index >= self._size:
            self.append(value)
            return
        # Находим узел, ПОСЛЕ которого нужно вставить (на позиции index - 1).
        prev = self._node_at(index - 1)
        prev.next = Node(value, prev.next)
        self._size += 1

    # ------------------------------------------------------------------ #
    # Вспомогательные методы
    # ------------------------------------------------------------------ #
    def _node_at(self, index: int) -> Node[T]:
        """Вернуть узел по индексу. Поддерживаем отрицательные индексы."""
        if index < 0:
            index += self._size
        if index < 0 or index >= self._size:
            raise IndexError("list index out of range")
        # Односвязный список позволяет идти только вперёд от головы: O(n).
        node = self._head
        for _ in range(index):
            assert node is not None  # гарантировано проверкой границ выше
            node = node.next
        assert node is not None
        return node

    # ------------------------------------------------------------------ #
    # Дандерные методы доступа к элементам
    # ------------------------------------------------------------------ #
    def __len__(self) -> int:
        return self._size

    def __getitem__(self, index: int) -> T:
        """Чтение по индексу: list[i]."""
        return self._node_at(index).value

    def __setitem__(self, index: int, value: T) -> None:
        """Запись по индексу: list[i] = value."""
        self._node_at(index).value = value

    def __delitem__(self, index: int) -> None:
        """Удаление по индексу: del list[i]."""
        if index < 0:
            index += self._size
        if index < 0 or index >= self._size:
            raise IndexError("list index out of range")
        if index == 0:
            # Удаляем голову: новой головой становится следующий узел.
            assert self._head is not None
            self._head = self._head.next
            if self._head is None:
                self._tail = None
        else:
            # Находим предыдущий узел и «перепрыгиваем» удаляемый.
            prev = self._node_at(index - 1)
            removed = prev.next
            assert removed is not None
            prev.next = removed.next
            if removed is self._tail:
                self._tail = prev
        self._size -= 1

    def __iter__(self) -> Iterator[T]:
        """Перебор значений от головы к хвосту."""
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def __repr__(self) -> str:
        return f"SinglyLinkedList([{', '.join(repr(v) for v in self)}])"

    def __eq__(self, other: object) -> bool:
        """Списки равны, если равны длины и все элементы попарно."""
        if not isinstance(other, SinglyLinkedList):
            return NotImplemented
        if len(self) != len(other):
            return False
        return all(a == b for a, b in zip(self, other))

    # ------------------------------------------------------------------ #
    # Два варианта проверки вхождения элемента
    # ------------------------------------------------------------------ #
    def __contains__(self, value: T) -> bool:
        """Вариант 1: магический метод для оператора `value in list`.

        Проходим по ЗНАЧЕНИЯМ через итератор и сравниваем.
        """
        for item in self:
            if item == value:
                return True
        return False

    def find(self, value: T) -> int:
        """Вариант 2 (ядро): ручной обход УЗЛОВ.

        Возвращает индекс первого вхождения или -1, если элемента нет.
        """
        index = 0
        node = self._head
        while node is not None:
            if node.value == value:
                return index
            node = node.next
            index += 1
        return -1

    def contains(self, value: T) -> bool:
        """Вариант 2 (обёртка): булев ответ на основе find()."""
        return self.find(value) != -1

    # ------------------------------------------------------------------ #
    # Разворот списка
    # ------------------------------------------------------------------ #
    def reverse(self) -> None:
        """Развернуть список на месте за O(n) без доп. памяти.

        Классический приём трёх указателей: на каждом шаге перенаправляем
        ссылку next текущего узла на предыдущий.
        """
        prev: Optional[Node[T]] = None
        curr: Optional[Node[T]] = self._head
        # После разворота бывшая голова станет хвостом.
        self._tail = self._head
        while curr is not None:
            nxt = curr.next  # запоминаем следующий, пока не потеряли ссылку
            curr.next = prev  # разворачиваем ссылку назад
            prev = curr       # сдвигаем окно из трёх указателей вперёд
            curr = nxt
        self._head = prev  # последний обработанный узел — новая голова
