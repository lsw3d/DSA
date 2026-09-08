"""Тесты для префиксного дерева (pytest).

Покрываем все методы: insert, __contains__ (точное совпадение),
starts_with (префикс), suggest (варианты + ограничение limit),
пустой префикс, len, __iter__ и добавление нового слова.
"""

from trie import Trie

WORDS = ["car", "card", "care", "cargo", "dog", "door"]


def build_trie() -> Trie:
    trie = Trie()
    for word in WORDS:
        trie.insert(word)
    return trie


def test_insert_len_and_contains() -> None:
    trie = build_trie()
    assert len(trie) == len(WORDS)
    # __contains__ — точное совпадение слова, а не префикса.
    assert "car" in trie
    assert "care" in trie
    assert "ca" not in trie      # это только префикс, не слово
    assert "cat" not in trie


def test_starts_with() -> None:
    trie = build_trie()
    assert trie.starts_with("car") is True
    assert trie.starts_with("do") is True
    assert trie.starts_with("xyz") is False


def test_suggest_returns_completions() -> None:
    trie = build_trie()
    # Все слова с префиксом "car" (в алфавитном порядке).
    assert trie.suggest("car") == ["car", "card", "care", "cargo"]
    assert trie.suggest("do") == ["dog", "door"]
    # Префикс, которого нет, даёт пустой список.
    assert trie.suggest("zzz") == []


def test_suggest_respects_limit() -> None:
    trie = build_trie()
    limited = trie.suggest("car", limit=2)
    assert len(limited) == 2
    assert limited == ["car", "card"]


def test_empty_prefix_returns_all_words() -> None:
    trie = build_trie()
    # Пустой префикс — все слова дерева.
    assert trie.suggest("") == sorted(WORDS)
    # __iter__ тоже обходит все слова.
    assert sorted(trie) == sorted(WORDS)


def test_insert_new_word_becomes_suggestable() -> None:
    trie = build_trie()
    assert "carbon" not in trie
    trie.insert("carbon")
    assert "carbon" in trie
    assert len(trie) == len(WORDS) + 1
    # Новое слово теперь предлагается в автодополнении.
    assert "carbon" in trie.suggest("car")


def test_duplicate_insert_does_not_grow_size() -> None:
    trie = build_trie()
    before = len(trie)
    trie.insert("car")  # уже есть
    assert len(trie) == before


def test_repr() -> None:
    trie = build_trie()
    assert repr(trie) == f"Trie(size={len(WORDS)})"
