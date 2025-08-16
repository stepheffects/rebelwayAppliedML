import pytest
import json
import tempfile
import os
from unittest.mock import patch, mock_open
from library.library import Library

class TestLibrary:
    @pytest.fixture
    def sample_json_data(self):
        return {
            "Books": {
                "978123": {
                    "title": "The Great Gatsby",
                    "author": "F. Scott Fitzgerald",
                    "genre": "Fiction",
                    "year": "1925"
                },
                "978456": {
                    "title": "To Kill a Mockingbird",
                    "author": "Harper Lee", 
                    "genre": "Fiction",
                    "year": "1960"
                }
            }
        }

    @pytest.fixture
    def temp_json_file(self, sample_json_data):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            json.dump(sample_json_data, temp_file)
            temp_file_path = temp_file.name
        
        yield temp_file_path
        
        if os.path.exists(temp_file_path):
            os.unlink(temp_file_path)

    @pytest.fixture
    def library_instance(self, temp_json_file):
        return Library(
            database_path=temp_json_file,
            database={}
        )

    def test_library_creation(self):
        library = Library(
            database_path="/path/to/db.json",
            database={}
        )
        
        assert library.database_path == "/path/to/db.json"
        assert library.database == {}
        assert library.isActive == False
        assert library.id is not None

    def test_populate_library_database(self, library_instance, sample_json_data):
        library_instance.populate_library_database()
        
        assert len(library_instance.database) == 2
        assert "978123" in library_instance.database
        assert "978456" in library_instance.database

    def test_search_books_found(self, library_instance):
        library_instance.database = {
            "978123": Book(title="The Great Gatsby", author="F. Scott Fitzgerald", genre="Fiction", year="1925", isbn="978123")
        }
        
        with patch('builtins.print') as mock_print:
            result = library_instance.search_books("Gatsby")
            assert len(result) == 1
            assert result[0].title == "The Great Gatsby"

    def test_search_books_not_found(self, library_instance):
        library_instance.database = {}
        
        with patch('builtins.print') as mock_print:
            result = library_instance.search_books("Nonexistent")
            assert len(result) == 0
            mock_print.assert_called_with("No books found")

    def test_search_books_case_insensitive(self, library_instance):
        library_instance.database = {
            "978123": Book(title="The Great Gatsby", author="F. Scott Fitzgerald", genre="Fiction", year="1925", isbn="978123")
        }
        
        result = library_instance.search_books("gatsby")
        assert len(result) == 1

    def test_get_total_book_count_bug(self, library_instance):
        library_instance.database = {"978123": {}, "978456": {}}
        
        with pytest.raises(TypeError):
            library_instance.get_total_book_count()

    def test_add_book_to_library(self, library_instance):
        book = Book(title="New Book", author="New Author", genre="Fiction", year="2023", isbn="978999")
        
        with patch('builtins.open', mock_open()) as mock_file:
            with patch('json.dump') as mock_json_dump:
                with patch('builtins.print') as mock_print:
                    library_instance.add_book_to_library(book)
                    
                    assert book.isbn in library_instance.database
                    mock_print.assert_called_with("Added New Book by New Author to the library.")

    def test_remove_book_from_library_by_query_found(self, library_instance):
        book = Book(title="Test Book", author="Test Author", genre="Fiction", year="2023", isbn="978123")
        library_instance.database = {"978123": book}
        
        with patch('builtins.open', mock_open()) as mock_file:
            with patch('json.dump') as mock_json_dump:
                with patch('builtins.print') as mock_print:
                    library_instance.remove_book_from_library_by_query("Test Book")

    def test_remove_book_from_library_by_query_not_found(self, library_instance):
        library_instance.database = {}
        
        with patch('builtins.print') as mock_print:
            library_instance.remove_book_from_library_by_query("Nonexistent")
            mock_print.assert_called_with("No items found matching 'Nonexistent'")

    def test_empty_library_with_books(self, library_instance):
        library_instance.database = {"978123": {}, "978456": {}}
        
        with patch('builtins.open', mock_open()) as mock_file:
            with patch('json.dump') as mock_json_dump:
                with patch('builtins.print') as mock_print:
                    library_instance.empty_library()
                    mock_print.assert_called_with("The library is empty")

    def test_empty_library_already_empty(self, library_instance):
        library_instance.database = {}
        
        with patch('builtins.print') as mock_print:
            library_instance.empty_library()
            mock_print.assert_called_with("The library is already empty")

    def test_remove_book_from_library_by_selection_not_implemented(self, library_instance):
        result = library_instance.remove_book_from_library_by_selection()
        assert result is None