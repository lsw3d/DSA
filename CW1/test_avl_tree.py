"""Тесты для АВЛ-дерева автомобилей (pytest).

Покрываем все методы: вставку, in-order обход (сортировка по стоимости),
инвариант сбалансированности, оба варианта проверки вхождения, удаление
(все три случая), len и сохранение/загрузку в файл.
"""

from pathlib import Path

from avl_tree import AVLTree
from car import SAMPLE_CARS, Car


def build_tree() -> AVLTree:
    """Собрать дерево из демонстрационного набора автомобилей."""
    tree = AVLTree()
    for car in SAMPLE_CARS:
        tree.insert(car)
    return tree


def test_insert_len_and_sorted_order() -> None:
    tree = build_tree()
    assert len(tree) == len(SAMPLE_CARS)
    # In-order обход должен выдавать автомобили по возрастанию стоимости.
    prices = [car.price for car in tree]
    assert prices == sorted(prices)


def test_stays_balanced_on_sorted_input() -> None:
    # Вставляем строго возрастающие ключи — худший случай для обычного BST.
    tree = AVLTree()
    for i in range(1, 16):
        tree.insert(Car(f"Brand{i}", f"VIN{i:05d}", 2.0, float(i), 150.0))
    # АВЛ обязано остаться сбалансированным, а высота — логарифмической.
    assert tree.is_balanced()
    assert tree.height() <= 5  # для 15 узлов идеальная высота = 4..5


def test_membership_variant1_by_price() -> None:
    # Вариант 1: проверка вхождения по ключу (стоимости).
    tree = build_tree()
    assert 55_000.0 in tree          # BMW
    assert 999_999.0 not in tree
    found = tree.search(120_000.0)   # Porsche
    assert found is not None and found.brand == "Porsche"


def test_membership_variant2_by_vin() -> None:
    # Вариант 2: проверка вхождения по не ключевому полю (VIN, обход O(n)).
    tree = build_tree()
    assert tree.contains_vin("WBA0BBBB0B0000002") is True
    assert tree.contains_vin("NO-SUCH-VIN") is False
    car = tree.find_by_vin("WP00IIII0I0000009")
    assert car is not None and car.brand == "Porsche"


def test_delete_all_three_cases() -> None:
    tree = build_tree()
    start = len(tree)

    # Удаляем лист/узел с одним потомком и узел с двумя потомками.
    assert tree.delete(12_000.0) is True   # Lada (минимальная цена)
    assert tree.delete(120_000.0) is True  # Porsche (максимальная цена)
    assert tree.delete(33_000.0) is True   # Ford (внутренний узел)

    assert len(tree) == start - 3
    assert 12_000.0 not in tree
    assert 33_000.0 not in tree
    # После удалений дерево остаётся сбалансированным и отсортированным.
    assert tree.is_balanced()
    prices = [car.price for car in tree]
    assert prices == sorted(prices)


def test_delete_missing_returns_false() -> None:
    tree = build_tree()
    assert tree.delete(1.0) is False
    assert len(tree) == len(SAMPLE_CARS)


def test_save_and_load_roundtrip(tmp_path: Path) -> None:
    tree = build_tree()
    path = tmp_path / "cars.json"
    tree.save(str(path))

    loaded = AVLTree.load(str(path))
    # Восстановленное дерево совпадает по размеру и по данным.
    assert len(loaded) == len(tree)
    assert loaded.is_balanced()
    original = [car.to_dict() for car in tree]
    restored = [car.to_dict() for car in loaded]
    assert restored == original


def test_repr_contains_size() -> None:
    tree = build_tree()
    assert f"size={len(tree)}" in repr(tree)
