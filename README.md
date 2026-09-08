# Алгоритмы и структуры данных (DSA)

Сборник лабораторных (LW) и курсовой (CW) работ. Каждая структура данных
реализована в отдельном модуле, к ней прилагаются тесты (`pytest`) и
бенчмарки (`timeit`).

## Требования

- Python 3.10+ (проверено на 3.14)
- `pytest` — единственная внешняя зависимость (нужна только для тестов)

Сторонних библиотек в самом коде нет — используется только стандартная
библиотека (`timeit`, `random`, `typing`, `dataclasses`).

## Установка

```bash
# (по желанию) виртуальное окружение
python3 -m venv .venv
source .venv/bin/activate

# зависимость для тестов
python3 -m pip install pytest
```

> Важно: тесты и бенчмарки импортируют соседние модули напрямую
> (например, `from hash_table import HashTable`), поэтому запускать их нужно
> **из каталога соответствующей работы** (`cd LW2` и т.д.).

## Быстрая проверка всего сразу

```bash
# все тесты во всех работах
python3 -m pytest LW2 LW3 CW1
```

---

## LW1 — теоретическая работа

Каталог `LW1/` содержит только отчёт (`Лабораторная_работа_1.docx`),
исполняемого кода нет — проверять нечего.

---

## LW2 — Хеш-таблица и односвязный список

Модули: `hash_table.py`, `singly_linked_list.py`.

```bash
cd LW2

# тесты
python3 -m pytest                                   # все тесты работы
python3 -m pytest test_hash_table.py                # только хеш-таблица
python3 -m pytest test_singly_linked_list.py        # только список

# бенчмарки
python3 benchmark_hash_table.py                     # вставка / поиск
python3 benchmark_singly_linked_list.py             # операции со списком

cd ..
```

---

## LW3 — «Массив» книг и двусвязный список машин

Модули: `book_array.py`, `car_doubly_linked_list.py`.

```bash
cd LW3

# тесты
python3 -m pytest                                   # все тесты работы
python3 -m pytest test_book_array.py                # массив книг
python3 -m pytest test_car_doubly_linked_list.py    # двусвязный список машин

# бенчмарки
python3 benchmark_book_array.py                     # quicksort / radix sort
python3 benchmark_car_doubly_linked_list.py         # сортировки списка

# демонстрационный запуск модулей (блок __main__)
python3 book_array.py
python3 car_doubly_linked_list.py

cd ..
```

---

## CW1 — Префиксное дерево (Trie) и АВЛ-дерево

Модули: `trie.py`, `avl_tree.py`, `car.py`; консольное приложение
автодополнения — `app_trie.py`.

```bash
cd CW1

# тесты
python3 -m pytest                                   # все тесты работы
python3 -m pytest test_trie.py                      # префиксное дерево
python3 -m pytest test_avl_tree.py                  # АВЛ-дерево

# бенчмарки
python3 benchmark_trie.py                           # операции с Trie
python3 benchmark_avl_tree.py                       # операции с АВЛ-деревом

# интерактивное приложение (автодополнение слов)
python3 app_trie.py

cd ..
```
