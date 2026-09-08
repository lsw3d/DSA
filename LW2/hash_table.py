"""Задание 2. Структура данных «Хеш-таблица» на основе односвязного списка.

Особенности реализации:
- коллизии разрешаются методом цепочек: массив бакетов, где каждый бакет —
  это НАШ односвязный список (SinglyLinkedList) из пар (key, value);
- никаких других структур данных (dict/set) не используется;
- доступ к элементам через дандерные методы (__getitem__, __setitem__,
  __delitem__, __len__, __iter__, __contains__);
- два варианта проверки вхождения ключа (см. __contains__ и contains).
"""

from __future__ import annotations

from typing import Generic, Hashable, Iterator, List, Optional, Tuple, TypeVar

from singly_linked_list import SinglyLinkedList

# Ключ должен быть хешируемым; значение — любого типа (Type Hinting).
K = TypeVar("K", bound=Hashable)
V = TypeVar("V")

# Каждый элемент бакета — пара (ключ, значение).
Pair = Tuple[K, V]


class HashTable(Generic[K, V]):
    """Хеш-таблица с разрешением коллизий методом цепочек."""

    def __init__(self, capacity: int = 8) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity: int = capacity
        self._size: int = 0
        # Массив бакетов: обычный список фиксированной длины,
        # каждый элемент — отдельный односвязный список пар (key, value).
        self._buckets: List[SinglyLinkedList[Pair]] = [
            SinglyLinkedList() for _ in range(capacity)
        ]

    # ------------------------------------------------------------------ #
    # Вспомогательные методы
    # ------------------------------------------------------------------ #
    def _index(self, key: K) -> int:
        """Номер бакета для ключа: остаток от деления хеша на вместимость."""
        return hash(key) % self._capacity

    def _find_pair(self, key: K) -> Optional[Pair]:
        """Найти пару (key, value) в нужном бакете или вернуть None."""
        bucket = self._buckets[self._index(key)]
        for pair in bucket:  # обход цепочки (короткий, если мало коллизий)
            if pair[0] == key:
                return pair
        return None

    # ------------------------------------------------------------------ #
    # Дандерные методы доступа к элементам
    # ------------------------------------------------------------------ #
    def __len__(self) -> int:
        return self._size

    def __setitem__(self, key: K, value: V) -> None:
        """Вставка/обновление: table[key] = value."""
        bucket = self._buckets[self._index(key)]
        # Если ключ уже есть — обновляем значение (одна запись по индексу).
        # enumerate идёт по цепочке за O(len(bucket)) через __iter__.
        for idx, pair in enumerate(bucket):
            if pair[0] == key:
                bucket[idx] = (key, value)
                return
        # Иначе добавляем новую пару в конец цепочки.
        bucket.append((key, value))
        self._size += 1

    def __getitem__(self, key: K) -> V:
        """Чтение: table[key]. Бросаем KeyError, если ключа нет."""
        pair = self._find_pair(key)
        if pair is None:
            raise KeyError(key)
        return pair[1]

    def __delitem__(self, key: K) -> None:
        """Удаление: del table[key]."""
        bucket = self._buckets[self._index(key)]
        for idx, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[idx]  # используем __delitem__ односвязного списка
                self._size -= 1
                return
        raise KeyError(key)

    def __iter__(self) -> Iterator[K]:
        """Перебор ключей по всем бакетам."""
        for bucket in self._buckets:
            for pair in bucket:
                yield pair[0]

    def __repr__(self) -> str:
        items = ", ".join(f"{k!r}: {self[k]!r}" for k in self)
        return f"HashTable({{{items}}})"

    # ------------------------------------------------------------------ #
    # Два варианта проверки вхождения ключа
    # ------------------------------------------------------------------ #
    def __contains__(self, key: K) -> bool:
        """Вариант 1: магический метод для оператора `key in table`.

        Опирается на _find_pair (сразу прыгаем в нужный бакет по хешу).
        """
        return self._find_pair(key) is not None

    def contains(self, key: K) -> bool:
        """Вариант 2: явный метод с прямым обходом бакета.

        Логика та же (хеш -> бакет -> обход цепочки), но без общего
        помощника — чтобы показать, как проверка устроена «изнутри».
        """
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                return True
        return False

    # ------------------------------------------------------------------ #
    # Удобные методы
    # ------------------------------------------------------------------ #
    def get(self, key: K, default: Optional[V] = None) -> Optional[V]:
        """Вернуть значение по ключу или default, не бросая исключение."""
        pair = self._find_pair(key)
        return pair[1] if pair is not None else default

    def keys(self) -> Iterator[K]:
        for key in self:
            yield key

    def values(self) -> Iterator[V]:
        for bucket in self._buckets:
            for pair in bucket:
                yield pair[1]

    def items(self) -> Iterator[Pair]:
        for bucket in self._buckets:
            for pair in bucket:
                yield pair
