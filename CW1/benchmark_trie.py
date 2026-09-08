"""Бенчмарки для префиксного дерева (модуль timeit).

Бенчмарк 1: вставка N сгенерированных слов.
Бенчмарк 2: N запросов автодополнения по префиксу (suggest).
"""

import random
import string
import timeit
from typing import Callable, List

from trie import Trie


def _make_words(n: int, length: int = 6) -> List[str]:
    """Сгенерировать n псевдослучайных слов из строчных латинских букв."""
    letters = string.ascii_lowercase
    return ["".join(random.choice(letters) for _ in range(length)) for _ in range(n)]


def benchmark_insert(n: int) -> float:
    """Измеряем время вставки n слов в префиксное дерево."""
    words = _make_words(n)

    def run() -> None:
        trie = Trie()
        for word in words:
            trie.insert(word)

    return timeit.timeit(run, number=1)


def benchmark_suggest(n: int) -> float:
    """Измеряем время n запросов автодополнения по двухбуквенному префиксу."""
    words = _make_words(n)
    trie = Trie()
    for word in words:
        trie.insert(word)
    prefixes = [w[:2] for w in words]

    def run() -> None:
        for prefix in prefixes:
            _ = trie.suggest(prefix, limit=5)

    return timeit.timeit(run, number=1)


def _report(title: str, fn: Callable[[int], float], n: int) -> None:
    seconds = fn(n)
    print(f"{title} (N={n}): {seconds:.6f} c")


if __name__ == "__main__":
    print("=== Бенчмарки: префиксное дерево ===")
    _report("insert", benchmark_insert, 20_000)
    _report("suggest", benchmark_suggest, 5_000)
