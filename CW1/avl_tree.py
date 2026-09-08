"""Задание 1. Структура данных «АВЛ-дерево».

АВЛ-дерево — это сбалансированное двоичное дерево поиска. После каждой
вставки/удаления высоты левого и правого поддеревьев любого узла отличаются
не более чем на 1. Это гарантирует поиск/вставку/удаление за O(log n).

Особенности реализации:
- элементы — экземпляры Car, КЛЮЧ = стоимость (price);
- балансировка через 4 случая поворотов (LL, RR, LR, RL);
- сохранение/загрузка состояния в JSON-файл;
- два варианта проверки вхождения:
    1) __contains__(price) — спуск по дереву по ключу за O(log n);
    2) find_by_vin(vin)    — обход по значению (не ключевое поле) за O(n).
"""

from __future__ import annotations

import json
from typing import Iterator, List, Optional

from car import Car


class AVLNode:
    """Узел АВЛ-дерева.

    Хранит автомобиль, его ключ (стоимость), ссылки на потомков и высоту
    поддерева (нужна для быстрого вычисления баланса).
    """

    __slots__ = ("car", "key", "left", "right", "height")

    def __init__(self, car: Car) -> None:
        self.car: Car = car
        self.key: float = car.price  # ключ = стоимость
        self.left: Optional["AVLNode"] = None
        self.right: Optional["AVLNode"] = None
        # Высота листа равна 1 (у пустого поддерева высота считается 0).
        self.height: int = 1


class AVLTree:
    """АВЛ-дерево автомобилей с ключом по стоимости."""

    def __init__(self) -> None:
        self._root: Optional[AVLNode] = None
        self._size: int = 0

    # ------------------------------------------------------------------ #
    # Вспомогательные функции высоты и баланса
    # ------------------------------------------------------------------ #
    @staticmethod
    def _height(node: Optional[AVLNode]) -> int:
        """Высота узла; у пустого поддерева высота 0."""
        return node.height if node is not None else 0

    def _update_height(self, node: AVLNode) -> None:
        """Пересчитать высоту узла по высотам потомков."""
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance_factor(self, node: AVLNode) -> int:
        """Баланс-фактор = высота(левое) - высота(правое).

        Допустимые значения: -1, 0, 1. Иначе узел нужно балансировать.
        """
        return self._height(node.left) - self._height(node.right)

    # ------------------------------------------------------------------ #
    # Повороты — базовые операции восстановления баланса
    # ------------------------------------------------------------------ #
    def _rotate_right(self, y: AVLNode) -> AVLNode:
        """Малый правый поворот (случай перекоса влево, LL)."""
        x = y.left
        assert x is not None
        t2 = x.right
        # Выполняем поворот.
        x.right = y
        y.left = t2
        # Высоты изменились у y (нижний) и x (новый корень поддерева).
        self._update_height(y)
        self._update_height(x)
        return x  # новый корень поддерева

    def _rotate_left(self, x: AVLNode) -> AVLNode:
        """Малый левый поворот (случай перекоса вправо, RR)."""
        y = x.right
        assert y is not None
        t2 = y.left
        # Выполняем поворот.
        y.left = x
        x.right = t2
        self._update_height(x)
        self._update_height(y)
        return y  # новый корень поддерева

    def _rebalance(self, node: AVLNode) -> AVLNode:
        """Восстановить баланс узла, разобрав 4 классических случая."""
        self._update_height(node)
        balance = self._balance_factor(node)

        # Левый перекос.
        if balance > 1:
            assert node.left is not None
            # LR: сначала левый поворот левого потомка, затем правый.
            if self._balance_factor(node.left) < 0:
                node.left = self._rotate_left(node.left)
            # LL: правый поворот.
            return self._rotate_right(node)

        # Правый перекос.
        if balance < -1:
            assert node.right is not None
            # RL: сначала правый поворот правого потомка, затем левый.
            if self._balance_factor(node.right) > 0:
                node.right = self._rotate_right(node.right)
            # RR: левый поворот.
            return self._rotate_left(node)

        # Баланс в норме — узел не меняется.
        return node

    # ------------------------------------------------------------------ #
    # Вставка
    # ------------------------------------------------------------------ #
    def insert(self, car: Car) -> None:
        """Добавить автомобиль. Ключ — стоимость (car.price)."""
        self._root = self._insert(self._root, car)

    def _insert(self, node: Optional[AVLNode], car: Car) -> AVLNode:
        # Дошли до пустого места — создаём новый узел (лист).
        if node is None:
            self._size += 1
            return AVLNode(car)

        # Обычная вставка в двоичное дерево поиска по ключу-стоимости.
        if car.price < node.key:
            node.left = self._insert(node.left, car)
        else:
            # Равные ключи (одинаковая цена) уходят в правое поддерево —
            # дубликаты по стоимости допускаются.
            node.right = self._insert(node.right, car)

        # На обратном ходе рекурсии балансируем каждый пройденный узел.
        return self._rebalance(node)

    # ------------------------------------------------------------------ #
    # Удаление
    # ------------------------------------------------------------------ #
    def delete(self, price: float) -> bool:
        """Удалить первый найденный автомобиль с данной стоимостью.

        Возвращает True, если элемент найден и удалён, иначе False.
        """
        before = self._size
        self._root = self._delete(self._root, price)
        return self._size < before

    def _min_node(self, node: AVLNode) -> AVLNode:
        """Самый левый (минимальный по ключу) узел поддерева."""
        while node.left is not None:
            node = node.left
        return node

    def _delete(self, node: Optional[AVLNode], price: float) -> Optional[AVLNode]:
        if node is None:
            return None  # ключ не найден

        # Ищем узел по ключу-стоимости.
        if price < node.key:
            node.left = self._delete(node.left, price)
        elif price > node.key:
            node.right = self._delete(node.right, price)
        else:
            # Нашли узел для удаления. Разбираем три случая.
            if node.left is None or node.right is None:
                # 0 или 1 потомок: подставляем существующего потомка.
                child = node.left if node.left is not None else node.right
                self._size -= 1
                node = child  # может стать None
            else:
                # 2 потомка: заменяем данные на преемника (минимум справа),
                # затем удаляем этот преемник из правого поддерева.
                successor = self._min_node(node.right)
                node.car = successor.car
                node.key = successor.key
                node.right = self._delete(node.right, successor.key)

        # Если поддерево стало пустым — балансировать нечего.
        if node is None:
            return None

        # Восстанавливаем баланс на обратном ходе.
        return self._rebalance(node)

    # ------------------------------------------------------------------ #
    # Вариант 1 проверки вхождения: спуск по дереву по ключу (стоимости)
    # ------------------------------------------------------------------ #
    def __contains__(self, price: float) -> bool:
        """`price in tree` — есть ли автомобиль с такой стоимостью. O(log n)."""
        node = self._root
        while node is not None:
            if price == node.key:
                return True
            node = node.left if price < node.key else node.right
        return False

    def search(self, price: float) -> Optional[Car]:
        """Вернуть автомобиль по стоимости (или None). Тоже спуск по ключу."""
        node = self._root
        while node is not None:
            if price == node.key:
                return node.car
            node = node.left if price < node.key else node.right
        return None

    # ------------------------------------------------------------------ #
    # Вариант 2 проверки вхождения: обход по значению (не ключевое поле)
    # ------------------------------------------------------------------ #
    def find_by_vin(self, vin: str) -> Optional[Car]:
        """Найти автомобиль по VIN.

        VIN не является ключом дерева, поэтому нельзя воспользоваться
        свойством поиска — приходится обойти все узлы (in-order) за O(n).
        """
        for car in self:
            if car.vin == vin:
                return car
        return None

    def contains_vin(self, vin: str) -> bool:
        """Булева обёртка над find_by_vin — второй вариант проверки вхождения."""
        return self.find_by_vin(vin) is not None

    # ------------------------------------------------------------------ #
    # Обход, длина, представление
    # ------------------------------------------------------------------ #
    def __iter__(self) -> Iterator[Car]:
        """In-order обход: автомобили по возрастанию стоимости."""
        yield from self._inorder(self._root)

    def _inorder(self, node: Optional[AVLNode]) -> Iterator[Car]:
        if node is not None:
            yield from self._inorder(node.left)
            yield node.car
            yield from self._inorder(node.right)

    def __len__(self) -> int:
        return self._size

    def height(self) -> int:
        """Высота всего дерева (для проверки сбалансированности в тестах)."""
        return self._height(self._root)

    def is_balanced(self) -> bool:
        """Проверить инвариант АВЛ: |баланс| <= 1 во всех узлах."""

        def check(node: Optional[AVLNode]) -> bool:
            if node is None:
                return True
            if abs(self._balance_factor(node)) > 1:
                return False
            return check(node.left) and check(node.right)

        return check(self._root)

    def __repr__(self) -> str:
        prices = [car.price for car in self]
        return f"AVLTree(size={self._size}, prices={prices})"

    # ------------------------------------------------------------------ #
    # Сохранение и загрузка состояния (JSON)
    # ------------------------------------------------------------------ #
    def save(self, path: str) -> None:
        """Сохранить дерево в файл.

        Записываем автомобили в отсортированном (in-order) порядке в JSON.
        """
        cars: List[dict] = [car.to_dict() for car in self]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(cars, f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path: str) -> "AVLTree":
        """Загрузить дерево из файла, заново вставляя автомобили."""
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        tree = cls()
        for item in data:
            tree.insert(Car.from_dict(item))
        return tree
