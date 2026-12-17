import pytest
from library import Book, Library


@pytest.fixture
def empty_library():
    return Library()


@pytest.fixture
def populated_library():
    lib = Library()
    lib.add_book(Book("Война и мир", "Толстой", 1869, 3))
    lib.add_book(Book("Преступление и наказание", "Достоевский", 1866, 2))
    lib.add_book(Book("Идиот", "Достоевский", 1869, 1))
    lib.add_book(Book("Мастер и Маргарита", "Булгаков", 1967, 4))
    return lib


def test_book_creation():
    b = Book("1984", "Оруэлл", 1949, 5)
    assert b.title == "1984"
    assert b.copies == 5


@pytest.mark.parametrize("title,author,year,copies", [
    ("", "Автор", 2000, 1),
    ("Книга", "", 2000, 1),
    ("Книга", "Автор", -5, 1),
    ("Книга", "Автор", 2000, -1),
])
def test_book_invalid_params(title, author, year, copies):
    with pytest.raises(ValueError):
        Book(title, author, year, copies)


def test_empty_library(empty_library):
    assert empty_library.is_empty() is True
    assert empty_library.total_copies() == 0


def test_add_invalid_type(empty_library):
    with pytest.raises(TypeError):
        empty_library.add_book("Не книга")


@pytest.mark.parametrize("author,expected_count", [
    ("Достоевский", 2),
    ("достоевский", 2),
    ("Толстой", 1),
    ("Чехов", 0),
])
def test_find_by_author(populated_library, author, expected_count):
    assert len(populated_library.find_by_author(author)) == expected_count


def test_find_by_year_range(populated_library):
    books = populated_library.find_by_year_range(1860, 1870)
    assert len(books) == 3
    with pytest.raises(ValueError):
        populated_library.find_by_year_range(1900, 1800)


def test_remove_book(populated_library):
    assert populated_library.remove_book("Идиот") is True
    assert populated_library.total_copies() == 9
    assert populated_library.remove_book("Несуществующая") is False
