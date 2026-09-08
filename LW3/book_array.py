"""Задание 1. Структура данных «Массив» из книг (Book).

Реализованы два алгоритма сортировки:
- quicksort_by_pages   — быстрая сортировка ПО ВОЗРАСТАНИЮ по полю «кол-во страниц»;
- radix_sort_by_price_desc — сортировка ПО ОСНОВАНИЮ (поразрядная) ПО УБЫВАНИЮ
  по полю «стоимость».

Всё реализовано с использованием Type Hinting и подробных комментариев,
чтобы алгоритмы было легко объяснить на защите.
"""

from __future__ import annotations

from typing import Iterator, List


class Book:
    """Книга: набор полей по заданию (автор, издательство, кол-во страниц,
    стоимость, ISBN)."""

    __slots__ = ("author", "publisher", "pages", "price", "isbn")

    def __init__(
        self,
        author: str,
        publisher: str,
        pages: int,
        price: int,
        isbn: str,
    ) -> None:
        self.author: str = author
        self.publisher: str = publisher
        self.pages: int = pages
        # Стоимость держим целочисленной — так корректно работает поразрядная
        # сортировка (radix), которая определена для неотрицательных целых.
        self.price: int = price
        self.isbn: str = isbn

    def __repr__(self) -> str:
        return (
            f"Book(author={self.author!r}, pages={self.pages}, "
            f"price={self.price}, isbn={self.isbn!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        return (
            self.author == other.author
            and self.publisher == other.publisher
            and self.pages == other.pages
            and self.price == other.price
            and self.isbn == other.isbn
        )


class BookArray:
    """«Массив» книг — тонкая обёртка над списком Python.

    Даёт индексный доступ через дандер-методы и содержит методы сортировки.
    """

    def __init__(self, books: List[Book] | None = None) -> None:
        # Храним элементы в обычном списке (это и есть наш «массив»).
        self._items: List[Book] = list(books) if books is not None else []

    # ------------------------------------------------------------------ #
    # Базовые операции доступа
    # ------------------------------------------------------------------ #
    def append(self, book: Book) -> None:
        """Добавить книгу в конец массива."""
        self._items.append(book)

    def __len__(self) -> int:
        return len(self._items)

    def __getitem__(self, index: int) -> Book:
        return self._items[index]

    def __setitem__(self, index: int, value: Book) -> None:
        self._items[index] = value

    def __iter__(self) -> Iterator[Book]:
        return iter(self._items)

    def __repr__(self) -> str:
        return f"BookArray({self._items!r})"

    # ------------------------------------------------------------------ #
    # Быстрая сортировка (quicksort) ПО ВОЗРАСТАНИЮ по «кол-во страниц»
    # ------------------------------------------------------------------ #
    def quicksort_by_pages(self) -> None:
        """Отсортировать массив на месте по возрастанию поля pages.

        Классический quicksort со схемой разбиения Ломуто:
        - выбираем опорный элемент (pivot) — последний в отрезке;
        - переносим влево все элементы, чей pages <= pivot;
        - ставим pivot на его финальную позицию и рекурсивно сортируем
          левую и правую части.
        Средняя сложность O(n log n).
        """
        self._quicksort(0, len(self._items) - 1)

    def _quicksort(self, low: int, high: int) -> None:
        # Рекурсию продолжаем, пока в отрезке больше одного элемента.
        if low < high:
            pivot_index = self._partition(low, high)
            self._quicksort(low, pivot_index - 1)   # левая часть (< pivot)
            self._quicksort(pivot_index + 1, high)  # правая часть (> pivot)

    def _partition(self, low: int, high: int) -> int:
        """Разбиение Ломуто. Возвращает финальный индекс опорного элемента."""
        pivot = self._items[high].pages  # опорное значение — pages последнего
        i = low - 1  # граница области «меньше или равно pivot»
        for j in range(low, high):
            # Если текущий элемент не больше опорного — двигаем его влево.
            if self._items[j].pages <= pivot:
                i += 1
                self._items[i], self._items[j] = self._items[j], self._items[i]
        # Ставим опорный элемент сразу за найденной границей.
        self._items[i + 1], self._items[high] = self._items[high], self._items[i + 1]
        return i + 1

    # ------------------------------------------------------------------ #
    # Сортировка по основанию (radix) ПО УБЫВАНИЮ по «стоимость»
    # ------------------------------------------------------------------ #
    def radix_sort_by_price_desc(self) -> None:
        """Отсортировать массив на месте по убыванию поля price.

        LSD-поразрядная сортировка (Least Significant Digit):
        - идём от младшего разряда к старшему (единицы, десятки, ...);
        - на каждом разряде раскладываем элементы по 10 «корзинам» устойчиво
          (counting sort по одной цифре);
        - после обработки всех разрядов массив отсортирован ПО ВОЗРАСТАНИЮ,
          поэтому в конце разворачиваем его, получая УБЫВАНИЕ.
        Работает для неотрицательных целых стоимостей. Сложность O(d * n).
        """
        if not self._items:
            return

        max_price = max(book.price for book in self._items)
        exp = 1  # текущий разряд: 1 -> единицы, 10 -> десятки, и т.д.
        # Пока в максимальном числе остаются ещё не обработанные разряды.
        while max_price // exp > 0:
            self._counting_sort_by_digit(exp)
            exp *= 10

        # После LSD-сортировки массив по возрастанию — разворачиваем в убывание.
        self._items.reverse()

    def _counting_sort_by_digit(self, exp: int) -> None:
        """Устойчивая сортировка подсчётом по одной цифре (разряд exp)."""
        n = len(self._items)
        output: List[Book] = [self._items[0]] * n  # буфер результата
        count: List[int] = [0] * 10  # 10 возможных цифр (0..9)

        # 1) Считаем, сколько чисел имеют каждую цифру в текущем разряде.
        for book in self._items:
            digit = (book.price // exp) % 10
            count[digit] += 1

        # 2) Префиксные суммы -> позиции concов «корзин» в выходном массиве.
        for d in range(1, 10):
            count[d] += count[d - 1]

        # 3) Идём с конца ради устойчивости и расставляем элементы по местам.
        for i in range(n - 1, -1, -1):
            digit = (self._items[i].price // exp) % 10
            count[digit] -= 1
            output[count[digit]] = self._items[i]

        # 4) Копируем отсортированный по разряду результат обратно.
        self._items = output


def _demo_books() -> BookArray:
    """Демонстрационные данные: 10+ книг для проверки сортировок."""
    return BookArray(
        [
            Book("Кнут",       "Вильямс",   650, 3200, "978-1"),
            Book("Кормен",     "МИФ",       1312, 2500, "978-2"),
            Book("Мартин",     "Питер",     464, 1800, "978-3"),
            Book("Макконнелл", "Русская",   896, 2900, "978-4"),
            Book("Фаулер",     "Вильямс",   448, 1500, "978-5"),
            Book("Гамма",      "Питер",     395, 2100, "978-6"),
            Book("Троелсен",   "Апресс",    1300, 3500, "978-7"),
            Book("Лутц",       "Символ",    1600, 2700, "978-8"),
            Book("Бизли",      "ДМК",       752, 1900, "978-9"),
            Book("Скиена",     "Спрингер",  730, 2300, "978-10"),
            Book("Седжвик",    "Вильямс",   976, 3100, "978-11"),
            Book("Ахо",        "Вильямс",   1000, 2000, "978-12"),
        ]
    )


if __name__ == "__main__":
    arr = _demo_books()
    arr.quicksort_by_pages()
    print("Быстрая сортировка по возрастанию (pages):")
    for b in arr:
        print(f"  {b.pages:>5}  {b.author}")

    arr = _demo_books()
    arr.radix_sort_by_price_desc()
    print("\nСортировка по основанию по убыванию (price):")
    for b in arr:
        print(f"  {b.price:>5}  {b.author}")
