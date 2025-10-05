# Book Catalog System

A digital catalog system to organize Bob's books by category and sort them alphabetically.

## UML Diagram

```mermaid
classDiagram
    class Book {
        - id: int
        - title: string
        - authorId: int
        - category: string
        + __str__(): string
    }
    
    class Author {
        - id: int
        - name: string
        - birthYear: int
        + __str__(): string
    }
    
    class Shelf {
        - id: int
        - category: string
        - books: List~Book~
        + addBook(book: Book): void
        + sortBooks(): void
    }
    
    class Room {
        - id: int
        - shelves: List~Shelf~
        + addShelf(shelf: Shelf): void
        + organizeBooks(books: List~Book~): void
        + sortAllShelves(): void
        + displayCatalog(): void
    }
    
    Book --> Author : references
    Room --> Shelf : contains
    Shelf --> Book : contains
```

## Features

- **Category-based organization**: Books are organized into shelves by category
- **Alphabetical sorting**: Books within each shelf are sorted by title
- **Proper relationships**: Books reference authors by ID
- **File I/O support**: Can read/write author data from/to text files
- **Sample data generation**: Creates realistic test data using Faker library

## Project Structure

```
book_catalog/
├── book_catalog.py          # Main implementation with all classes and functions
├── main.py                  # Entry point to run the program
└── authors.txt              # Author data file (ID, Name, Birth Year)
```

## How to Run

1. **Install required dependencies:**
   ```bash
   pip install faker
   ```

2. **Run the program:**
   ```bash
   python main.py
   ```

## Classes Description

### Book
- Represents individual books with title, author reference, and category
- Stores book information including ID, title, author ID, and category

### Author
- Represents book authors with name and birth year
- Used to track author information for proper referencing

### Shelf
- Represents a physical shelf in Bob's room
- Contains multiple books of the same category
- Provides sorting functionality for books within the shelf

### Room
- Represents Bob's entire book collection
- Contains multiple shelves organized by category
- Provides methods to organize and sort the entire collection

## Implementation Steps

1. **Organize books into shelves by category**: Books are grouped by their category and placed on appropriate shelves
2. **Sort books by title**: Within each shelf, books are sorted alphabetically by title

## Sample Output

The program will display a catalog organized by shelves (one shelf per category) with books sorted alphabetically within each shelf.

Example output:
```
=== BOOK CATALOG ===

--- Shelf 1 (Fiction) ---
  - 1984
  - Animal Farm
  - Brave New World

--- Shelf 2 (Mystery) ---
  - The Maltese Falcon
  - The Murder of Roger Ackroyd
  - The Seven Dials Mystery
```

## File Format

The `authors.txt` file uses CSV format:
```
ID,Name,Birth Year
1,George Orwell,1903
2,J.K. Rowling,1965
3,Stephen King,1947
...
```