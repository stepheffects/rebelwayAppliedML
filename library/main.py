from library.book import Book
from library.library import Library

if __name__ == "__main__":
    print("=== Library Management System Demo ===\n")
    
    database = "./database.json"
    my_library = Library(database_path=database, database={})
    
    print("Initializing library...")
    try:
        my_library.populate_library_database()
        print(f"Library loaded with {my_library.get_total_book_count()} existing books\n")
    except FileNotFoundError:
        print("No existing database found. Starting with empty library.\n")
    
    print("=== Adding New Books ===")
    new_books = [
        Book(title="The Python Guide", author="Jane Doe", genre="Programming", year="2023"),
        Book(title="Machine Learning Basics", author="John Smith", genre="Technology", year="2022"),
        Book(title="Data Structures", author="Alice Johnson", genre="Computer Science", year="2021"),
        Book(title="The Great Gatsby", author="F. Scott Fitzgerald", genre="Fiction", year="1925")
    ]
    
    for book in new_books:
        my_library.add_book_to_library(book)
    
    print(f"\nTotal books in library: {my_library.get_total_book_count()}\n")
    
    print("=== Searching for Books ===")
    search_queries = ["Python", "Machine Learning", "Fiction", "Nonexistent Book"]
    
    for query in search_queries:
        print(f"Searching for '{query}':")
        results = my_library.search_books(query)
        print(f"Found {len(results)} result(s)\n")
    
    print("=== Removing Books ===")
    print("Removing books with 'Python' in the title/author/genre:")
    my_library.remove_book_from_library_by_query("Python")
    
    print(f"\nBooks remaining: {my_library.get_total_book_count()}\n")
    
    print("=== Final Library State ===")
    print("All remaining books:")
    my_library.search_books("")
    
    print(f"\nFinal book count: {my_library.get_total_book_count()}")
    print("\n=== Demo Complete ===")