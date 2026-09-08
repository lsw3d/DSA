"""Консольное приложение автодополнения на основе префиксного дерева.

Сценарий работы:
1. Пользователь вводит начало слова (префикс).
2. Приложение показывает пронумерованные варианты автодополнения из Trie
   и отдельный пункт «0 — None (ввести слово целиком)».
3. Пользователь нажимает цифру нужного варианта, либо 0.
4. Если выбран 0, пользователь дописывает слово полностью, и оно
   добавляется в префиксное дерево (в следующий раз будет предлагаться).

Логика дерева вынесена в модуль trie.py, поэтому её удобно тестировать
отдельно; здесь только консольный интерфейс ввода-вывода.
"""

from __future__ import annotations

from typing import List

from trie import Trie

# Стартовый словарь, которым наполняем дерево при запуске.
SEED_WORDS: List[str] = [
    "apple", "application", "apply", "apricot",
    "banana", "band", "bandana", "bank",
    "car", "card", "care", "career", "cargo",
    "dog", "door", "double", "down",
]

# Сколько вариантов автодополнения показывать максимум.
MAX_SUGGESTIONS = 9


def build_seed_trie() -> Trie:
    """Создать префиксное дерево и наполнить его стартовыми словами."""
    trie = Trie()
    for word in SEED_WORDS:
        trie.insert(word)
    return trie


def choose_completion(trie: Trie, prefix: str) -> None:
    """Показать варианты автодополнения для префикса и обработать выбор."""
    suggestions = trie.suggest(prefix, limit=MAX_SUGGESTIONS)

    if suggestions:
        print(f"\nВарианты автодополнения для «{prefix}»:")
        for i, word in enumerate(suggestions, start=1):
            print(f"  {i} — {word}")
    else:
        print(f"\nПодходящих слов для «{prefix}» не найдено.")
    print("  0 — None (ввести слово целиком)")

    raw = input("Выберите номер варианта: ").strip()
    if not raw.isdigit():
        print("Нужно ввести число. Пропускаю.")
        return

    choice = int(raw)
    if 1 <= choice <= len(suggestions):
        # Пользователь выбрал готовый вариант.
        print(f"Выбрано слово: {suggestions[choice - 1]}")
    elif choice == 0:
        # Варианта нет — даём дописать слово вручную и добавляем его.
        full = input("Введите слово целиком: ").strip()
        if full:
            trie.insert(full)
            print(f"Слово «{full}» добавлено в префиксное дерево.")
        else:
            print("Пустое слово не добавлено.")
    else:
        print("Такого номера нет в списке.")


def main() -> None:
    """Главный цикл консольного приложения."""
    trie = build_seed_trie()
    print("=== Автодополнение на префиксном дереве ===")
    print("Вводите начало слова. Пустая строка — выход.\n")

    while True:
        prefix = input("Введите префикс: ").strip()
        if not prefix:
            print("Выход.")
            break
        choose_completion(trie, prefix)
        print()  # пустая строка-разделитель между шагами


if __name__ == "__main__":
    main()
