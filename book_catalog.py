import random
from faker import Faker

class Author:
    def __init__(self, id, name, birth_year):
        self.id = id
        self.name = name
        self.birth_year = birth_year
    
    def __str__(self):
        return f"{self.name} ({self.birth_year})"

class Book:
    def __init__(self, id, title, author_id, category):
        self.id = id
        self.title = title
        self.author_id = author_id
        self.category = category
    
    def __str__(self):
        return f"{self.title} (ID: {self.id})"

class Shelf:
    def __init__(self, id, category):
        self.id = id
        self.category = category
        self.books = []
    
    def add_book(self, book):
        self.books.append(book)
    
    def get_books(self):
        return self.books
    
    def sort_books(self):
        self.books.sort(key=lambda book: book.title)

class Room:
    def __init__(self, id):
        self.id = id
        self.shelves = []
    
    def add_shelf(self, shelf):
        self.shelves.append(shelf)
    
    def get_shelves(self):
        return self.shelves
    
    def organize_by_category(self, books, room):
        # Create dictionary for categories
        category_books = {}
        
        for book in books:
            if book.category not in category_books:
                category_books[book.category] = []
            category_books[book.category].append(book)
        
        # Create shelves for each category
        for category, book_list in category_books.items():
            shelf = Shelf(len(room.shelves) + 1, category)
            for book in book_list:
                shelf.add_book(book)
            room.add_shelf(shelf)
    
    def sort_all_books(self):
        for shelf in self.shelves:
            shelf.sort_books()
    
    def display_catalog(self):
        print("\n=== BOOK CATALOG ===")
        for i, shelf in enumerate(self.shelves, 1):
            print(f"\n--- Shelf {i} ({shelf.category}) ---")
            for book in shelf.books:
                print(f"  - {book.title}")

def generate_sample_authors(count=10):
    fake = Faker()
    authors = []
    for i in range(count):
        author = Author(i+1, fake.name(), random.randint(1800, 2000))
        authors.append(author)
    return authors

def generate_sample_books(count=20):
    fake = Faker()
    books = []
    
    # Create list of authors
    authors = generate_sample_authors(5)
    
    categories = ["Fiction", "Drama", "Comedy", "Thriller", "Romance"]
    
    for i in range(count):
        book = Book(
            id=i+1,
            title=fake.sentence(nb_words=4),
            author_id=random.randint(1, len(authors)),
            category=random.choice(categories)
        )
        books.append(book)
    
    return books

# Function to read authors from file
def load_authors_from_file(filename="authors.txt"):
    authors = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                if line.strip():
                    parts = line.strip().split(',')
                    if len(parts) >= 3:
                        author = Author(int(parts[0]), parts[1], int(parts[2]))
                        authors.append(author)
    except FileNotFoundError:
        print(f"File {filename} not found. Creating examples.")
        authors = generate_sample_authors(5)
        save_authors_to_file(authors, filename)
    
    return authors

# Function to save authors to file
def save_authors_to_file(authors, filename="authors.txt"):
    with open(filename, 'w', encoding='utf-8') as file:
        for author in authors:
            file.write(f"{author.id},{author.name},{author.birth_year}\n")

# Main function
def main():
    # Create sample books
    books = generate_sample_books(15)
    
    # Create room
    room = Room(1)
    
    # Step 1: Organize books into shelves by category
    print("Step 1: Organizing books by category...")
    room.organize_by_category(books, room)
    
    # Step 2: Sort books by title
    print("Step 2: Sorting books by title...")
    room.sort_all_books()
    
    # Display final catalog
    room.display_catalog()

if __name__ == "__main__":
    main()