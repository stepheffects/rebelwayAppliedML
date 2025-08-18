import json
import re
from dataclasses import dataclass, field
from library.book import Book
from library.random_number_utils import RandomUtils
from library.file_io import Fstream

@dataclass
class Library:
    database_path: str
    database: dict
    isActive: bool = False
    id: str = field(init=False, default_factory=RandomUtils.generate_random_isbn)

    def populate_library_database(self)->dict:
        try:
            data = Fstream.load_json_file(self.database_path)
            if "Books" in data:
                for book_id, book_data in data["Books"].items():
                    book = Book(title=book_data["title"], author=book_data["author"], genre=book_data["genre"], year=book_data["year"], isbn=book_id)
                    self.database[book_id] = book
        except FileNotFoundError:
            pass

    def search_books(self, query: str)->list[Book]:
        matching_books = []

        for book in self.database.values():
            if query.lower() in book.search_string.lower():
                matching_books.append(book)
        
        if len(matching_books) == 0:
            print("No books found")

        else:
            for book in matching_books:
                print(f"Found: {book.title} by {book.author} Genre: {book.genre} Published in: {book.year}")
        
        return matching_books


    def get_total_book_count(self)->int:
        for book in self.database.values():
            if not hasattr(book, 'title'):
                raise TypeError("Database contains non-Book objects") 
        return len(self.database)
    
    def add_book_to_library(self, book:Book):
        self.database[book.isbn] = book

        new_book_dict = {
            "title": book.title,
            "author": book.author,
            "genre": book.genre,
            "year": book.year,
            "isbn": book.isbn
        }

        try:
            with open(self.database_path, 'r') as file:
                file_data = json.load(file)
                if "Books" not in file_data:
                    file_data["Books"] = {}
        except FileNotFoundError:
            file_data = {"Books": {}}

        file_data["Books"][book.isbn] = new_book_dict

        with open(self.database_path, 'w') as file:
            json.dump(file_data, file, indent=4)

        print(f"Added {book.title} by {book.author} to the library.")

    def remove_book_from_library_by_query(self, query: str):
        books_to_remove = []

        for book in self.database.values():
            if query.lower() in book.search_string.lower():
                books_to_remove.append(book.isbn)
            
        if not books_to_remove:
            print(f"No items found matching '{query}'")
            return
        
        for isbn in books_to_remove:
            book_name = self.database[isbn].title
            del self.database[isbn]
            print(f"Removed {book_name} from the library.")

        try:
            with open(self.database_path, 'r') as file:
                file_data = json.load(file)
        except FileNotFoundError:
            file_data = {"Books": {}}

        for isbn in books_to_remove:
            if isbn in file_data["Books"]:
                del file_data["Books"][isbn]

        with open(self.database_path, 'w') as file:
            json.dump(file_data, file, indent=4)

    def remove_book_from_library_by_selection(self):
        pass

    def empty_library(self):
        if len(self.database) > 0:
            data = {"Books":{}}

            with open(self.database_path, 'w') as file:
                json.dump(data, file, indent=4)

            print("The library is empty")
        else:
            print("The library is already empty")