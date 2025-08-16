from library.book import Book
from library.library import Library

if __name__ == "__main__":
    database = "./database.json"
    my_library = Library(database)