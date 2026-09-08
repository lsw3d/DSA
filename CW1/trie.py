"""Задание 2. Структура данных «Префиксное дерево» (Trie).

Префиксное дерево хранит слова по символам: каждый узел соответствует одной
букве, а путь от корня до отмеченного узла — целому слову. Такая структура
позволяет очень быстро находить все слова с заданным префиксом, что и нужно
для автодополнения.

Ключевые операции:
- insert(word)          — добавить слово, O(len(word));
- __contains__(word)    — точная проверка наличия слова, O(len(word));
- starts_with(prefix)   — есть ли хоть одно слово с таким префиксом;
- suggest(prefix, limit)— варианты автодополнения по префиксу.
"""

from __future__ import annotations

from typing import Dict, Iterator, List, Optional


class TrieNode:
    """Узел префиксного дерева.

    children — переходы по символам к дочерним узлам.
    is_end   — признак того, что здесь заканчивается какое-то слово.
    """

    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end: bool = False


class Trie:
    """Префиксное дерево (бор)."""

    def __init__(self) -> None:
        self._root: TrieNode = TrieNode()
        self._size: int = 0  # количество уникальных слов

    # ------------------------------------------------------------------ #
    # Добавление
    # ------------------------------------------------------------------ #
    def insert(self, word: str) -> None:
        """Добавить слово в дерево.

        Идём по символам; если перехода нет — создаём новый узел. В конце
        помечаем узел как конец слова.
        """
        if not word:
            return
        node = self._root
        for ch in word:
            # setdefault создаёт узел, только если такого ребёнка ещё нет.
            node = node.children.setdefault(ch, TrieNode())
        if not node.is_end:
            # Слово новое (раньше как отдельное слово не встречалось).
            node.is_end = True
            self._size += 1

    # ------------------------------------------------------------------ #
    # Поиск узла по префиксу — общий помощник
    # ------------------------------------------------------------------ #
    def _find_node(self, prefix: str) -> Optional[TrieNode]:
        """Спуститься по символам префикса и вернуть узел (или None)."""
        node = self._root
        for ch in prefix:
            nxt = node.children.get(ch)
            if nxt is None:
                return None
            node = nxt
        return node

    # ------------------------------------------------------------------ #
    # Проверки вхождения
    # ------------------------------------------------------------------ #
    def __contains__(self, word: str) -> bool:
        """`word in trie` — точное наличие слова (а не просто префикса)."""
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        """Есть ли в дереве хотя бы одно слово с данным префиксом."""
        return self._find_node(prefix) is not None

    # ------------------------------------------------------------------ #
    # Автодополнение
    # ------------------------------------------------------------------ #
    def suggest(self, prefix: str, limit: Optional[int] = None) -> List[str]:
        """Вернуть слова, начинающиеся с prefix (варианты автодополнения).

        Сначала находим узел, соответствующий префиксу, затем обходим его
        поддерево в глубину, собирая все завершённые слова. limit ограничивает
        количество вариантов (None — без ограничения).
        """
        node = self._find_node(prefix)
        if node is None:
            return []

        results: List[str] = []
        self._collect(node, prefix, results, limit)
        return results

    def _collect(
        self,
        node: TrieNode,
        prefix: str,
        results: List[str],
        limit: Optional[int],
    ) -> None:
        """Рекурсивно собрать слова из поддерева node в results."""
        if limit is not None and len(results) >= limit:
            return
        if node.is_end:
            results.append(prefix)
        # Обходим детей в алфавитном порядке — предсказуемый вывод.
        for ch in sorted(node.children):
            if limit is not None and len(results) >= limit:
                return
            self._collect(node.children[ch], prefix + ch, results, limit)

    # ------------------------------------------------------------------ #
    # Служебные методы
    # ------------------------------------------------------------------ #
    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[str]:
        """Перебрать все слова дерева (в алфавитном порядке)."""
        return iter(self.suggest("", None))

    def __repr__(self) -> str:
        return f"Trie(size={self._size})"
