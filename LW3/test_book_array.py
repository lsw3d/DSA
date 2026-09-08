"""Тесты для «Массива» книг (pytest).

Покрываем все методы: базовые операции доступа, быструю сортировку по
возрастанию (pages) и поразрядную сортировку по убыванию (price).
"""

from book_array import Book, BookArray


def _sample() -> BookArray:
    """Небольшой набор книг для тестов."""
    return BookArray(
        [
            Book("A", "P1", 300, 250, "1"),
            Book("B", "P2", 100, 40, "2"),
            Book("C", "P3", 500, 999, "3"),
            Book("D", "P4", 200, 7, "4"),
            Book("E", "P5", 400, 1000, "5"),
        ]
    )


def test_basic_operations() -> None:
    arr = BookArray()
    arr.append(Book("A", "P", 10, 100, "1"))
    arr.append(Book("B", "P", 20, 200, "2"))
    assert len(arr) == 2          # __len__
    assert arr[0].author == "A"   # __getitem__
    arr[0] = Book("Z", "P", 5, 50, "0")  # __setitem__
    assert arr[0].author == "Z"
    assert [b.author for b in arr] == ["Z", "B"]  # __iter__


def test_quicksort_by_pages_ascending() -> None:
    arr = _sample()
    arr.quicksort_by_pages()
    pages = [b.pages for b in arr]
    assert pages == [100, 200, 300, 400, 500]


def test_quicksort_matches_builtin_sorted() -> None:
    arr = _sample()
    expected = sorted((b.pages for b in arr))
    arr.quicksort_by_pages()
    assert [b.pages for b in arr] == expected


def test_quicksort_empty_and_single() -> None:
    empty = BookArray()
    empty.quicksort_by_pages()
    assert len(empty) == 0

    single = BookArray([Book("A", "P", 42, 100, "1")])
    single.quicksort_by_pages()
    assert [b.pages for b in single] == [42]


def test_radix_sort_by_price_descending() -> None:
    arr = _sample()
    arr.radix_sort_by_price_desc()
    prices = [b.price for b in arr]
    assert prices == [1000, 999, 250, 40, 7]


def test_radix_different_digit_lengths() -> None:
    # Числа с разным количеством разрядов должны корректно отсортироваться.
    arr = BookArray(
        [
            Book("A", "P", 1, 5, "1"),
            Book("B", "P", 1, 50000, "2"),
            Book("C", "P", 1, 300, "3"),
            Book("D", "P", 1, 42, "4"),
        ]
    )
    arr.radix_sort_by_price_desc()
    assert [b.price for b in arr] == [50000, 300, 42, 5]


def test_sorts_book_objects_not_only_field() -> None:
    # Проверяем, что переставляются именно объекты Book целиком.
    arr = _sample()
    arr.quicksort_by_pages()
    smallest = arr[0]
    assert isinstance(smallest, Book)
    assert smallest.pages == 100 and smallest.author == "B"
