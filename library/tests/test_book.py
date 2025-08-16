import pytest
from library.book import Book


class TestBook:
    def test_book_creation_with_defaults(self):
        book = Book(
            title="The Great Gatsby",
            author="F. Scott Fitzgerald", 
            genre="Fiction",
            year="1925"
        )
        
        assert book.title == "The Great Gatsby"
        assert book.author == "F. Scott Fitzgerald"
        assert book.genre == "Fiction"
        assert book.year == "1925"
        assert book.isbn is not None
        assert len(book.isbn) == 13

    def test_book_creation_with_custom_isbn(self):
        custom_isbn = "9781234567890"
        book = Book(
            title="Test Book",
            author="Test Author",
            genre="Test Genre", 
            year="2023",
            isbn=custom_isbn
        )
        
        assert book.isbn == custom_isbn

    def test_search_string_property(self):
        book = Book(
            title="The Great Gatsby",
            author="F. Scott Fitzgerald",
            genre="Fiction", 
            year="1925"
        )
        
        expected_search_string = "The Great Gatsby F. Scott Fitzgerald Fiction 1925"
        assert book.search_string == expected_search_string

    def test_book_immutability(self):
        book = Book(
            title="Test Book",
            author="Test Author",
            genre="Test Genre",
            year="2023"
        )
        
        with pytest.raises(AttributeError):
            book.title = "New Title"

    def test_book_ordering(self):
        book1 = Book(title="A", author="Author", genre="Genre", year="2020")
        book2 = Book(title="B", author="Author", genre="Genre", year="2020")
        
        assert book1 < book2

    def test_book_equality(self):
        book1 = Book(
            title="Same Title",
            author="Same Author", 
            genre="Same Genre",
            year="2020",
            isbn="1234567890123"
        )
        book2 = Book(
            title="Same Title",
            author="Same Author",
            genre="Same Genre", 
            year="2020",
            isbn="1234567890123"
        )
        
        assert book1 == book2