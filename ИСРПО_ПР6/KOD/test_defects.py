import pytest
from library import Book, Library


@pytest.fixture
def sample_lib():
    lib = Library()
    lib.add_book(Book("Война и мир", "Толстой", 1869, 3))
    lib.add_book(Book("Идиот", "Достоевский", 1870, 2))
    return lib


@pytest.mark.xfail(reason="Дефект #1: дубликат книги добавляется отдельно вместо увеличения copies")
def test_bug_duplicate_book(sample_lib):
    sample_lib.add_book(Book("Война и мир", "Толстой", 1869, 2))
    assert len(sample_lib._books) == 2
    assert sample_lib.total_copies() == 7


@pytest.mark.xfail(reason="Дефект #2: верхняя граница года (end) не включается в выборку")
def test_bug_year_range_inclusive(sample_lib):
    books = sample_lib.find_by_year_range(1869, 1870)
    assert len(books) == 2


@pytest.mark.xfail(reason="Дефект #3: при удалении удаляются все копии сразу вместо уменьшения на 1")
def test_bug_remove_single_copy(sample_lib):
    sample_lib.remove_book("Война и мир")
    assert sample_lib.total_copies() == 4


@pytest.mark.skip(reason="Функционал бронирования книг запланирован в следующей версии")
def test_reserve_book():
    pass
