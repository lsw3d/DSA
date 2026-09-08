"""Тесты для хеш-таблицы на основе односвязного списка (pytest).

Покрываем все методы: set/get/update, del, len, iter/keys/values/items,
коллизии, get с default, оба варианта проверки вхождения и KeyError.
"""

import pytest

from hash_table import HashTable


def test_set_get_and_len() -> None:
    table: HashTable[str, int] = HashTable()
    table["a"] = 1
    table["b"] = 2
    assert len(table) == 2
    assert table["a"] == 1
    assert table["b"] == 2


def test_update_existing_key() -> None:
    table: HashTable[str, int] = HashTable()
    table["x"] = 1
    table["x"] = 99          # обновление, длина не растёт
    assert table["x"] == 99
    assert len(table) == 1


def test_delitem_and_keyerror() -> None:
    table: HashTable[str, int] = HashTable()
    table["a"] = 1
    del table["a"]
    assert len(table) == 0
    with pytest.raises(KeyError):
        _ = table["a"]
    with pytest.raises(KeyError):
        del table["missing"]


def test_collisions_with_small_capacity() -> None:
    # Маленькая вместимость -> гарантированно будут коллизии в бакетах.
    table: HashTable[int, int] = HashTable(capacity=2)
    for i in range(10):
        table[i] = i * i
    assert len(table) == 10
    for i in range(10):
        assert table[i] == i * i


def test_membership_variant1_contains_operator() -> None:
    # Вариант 1: оператор in -> __contains__
    table: HashTable[str, int] = HashTable()
    table["key"] = 5
    assert "key" in table
    assert "nope" not in table


def test_membership_variant2_contains_method() -> None:
    # Вариант 2: явный метод contains()
    table: HashTable[str, int] = HashTable()
    table["key"] = 5
    assert table.contains("key") is True
    assert table.contains("nope") is False


def test_iter_keys_values_items() -> None:
    table: HashTable[str, int] = HashTable()
    table["a"] = 1
    table["b"] = 2
    table["c"] = 3
    # Порядок не гарантирован -> сравниваем как множества пар/значений.
    assert set(table) == {"a", "b", "c"}
    assert set(table.keys()) == {"a", "b", "c"}
    assert set(table.values()) == {1, 2, 3}
    assert set(table.items()) == {("a", 1), ("b", 2), ("c", 3)}


def test_get_with_default() -> None:
    table: HashTable[str, int] = HashTable()
    table["a"] = 1
    assert table.get("a") == 1
    assert table.get("missing") is None
    assert table.get("missing", -1) == -1


def test_repr() -> None:
    table: HashTable[str, int] = HashTable()
    table["only"] = 7
    assert repr(table) == "HashTable({'only': 7})"


def test_invalid_capacity() -> None:
    with pytest.raises(ValueError):
        HashTable(capacity=0)
