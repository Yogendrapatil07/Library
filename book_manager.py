"""
Book Manager Module
Handles all book-related operations: add, edit, delete, search
"""

from db import Database
from models import Book

class BookManager:
    """Manages all book operations"""
    
    def __init__(self):
        self.db = Database()
    
    def add_book(self, book):
        """Add a new book to the library"""
        self.db.connect()
        
        # Check if ISBN already exists
        existing = self.db.fetch_one(
            "SELECT * FROM books WHERE isbn = ?", 
            (book.isbn,)
        )
        
        if existing:
            self.db.disconnect()
            return False, "Book with this ISBN already exists!"
        
        query = """
            INSERT INTO books (title, author, isbn, category, quantity, available)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        result = self.db.execute_query(
            query, 
            (book.title, book.author, book.isbn, book.category, book.quantity, book.available)
        )
        
        self.db.disconnect()
        
        if result:
            return True, "Book added successfully!"
        return False, "Failed to add book!"
    
    def update_book(self, book):
        """Update an existing book"""
        self.db.connect()
        
        query = """
            UPDATE books 
            SET title = ?, author = ?, isbn = ?, category = ?, quantity = ?, available = ?
            WHERE book_id = ?
        """
        result = self.db.execute_query(
            query,
            (book.title, book.author, book.isbn, book.category, 
             book.quantity, book.available, book.book_id)
        )
        
        self.db.disconnect()
        
        if result:
            return True, "Book updated successfully!"
        return False, "Failed to update book!"
    
    def delete_book(self, book_id):
        """Delete a book from the library"""
        self.db.connect()
        
        # Check if book is currently issued
        issued = self.db.fetch_one(
            "SELECT * FROM transactions WHERE book_id = ? AND status = 'Issued'",
            (book_id,)
        )
        
        if issued:
            self.db.disconnect()
            return False, "Cannot delete! Book is currently issued."
        
        result = self.db.execute_query(
            "DELETE FROM books WHERE book_id = ?",
            (book_id,)
        )
        
        self.db.disconnect()
        
        if result:
            return True, "Book deleted successfully!"
        return False, "Failed to delete book!"
    
    def get_book_by_id(self, book_id):
        """Get book details by ID"""
        self.db.connect()
        data = self.db.fetch_one(
            "SELECT * FROM books WHERE book_id = ?",
            (book_id,)
        )
        self.db.disconnect()
        
        return Book.from_tuple(data) if data else None
    
    def get_book_by_isbn(self, isbn):
        """Get book details by ISBN"""
        self.db.connect()
        data = self.db.fetch_one(
            "SELECT * FROM books WHERE isbn = ?",
            (isbn,)
        )
        self.db.disconnect()
        
        return Book.from_tuple(data) if data else None
    
    def get_all_books(self):
        """Get all books from the library"""
        self.db.connect()
        data = self.db.fetch_all("SELECT * FROM books ORDER BY title")
        self.db.disconnect()
        
        return [Book.from_tuple(row) for row in data]
    
    def search_books(self, search_term, category=None):
        """Search books by title, author, or ISBN"""
        self.db.connect()
        
        if category and category != "All":
            query = """
                SELECT * FROM books 
                WHERE (title LIKE ? OR author LIKE ? OR isbn LIKE ?) 
                AND category = ?
                ORDER BY title
            """
            params = (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%", category)
        else:
            query = """
                SELECT * FROM books 
                WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?
                ORDER BY title
            """
            params = (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%")
        
        data = self.db.fetch_all(query, params)
        self.db.disconnect()
        
        return [Book.from_tuple(row) for row in data]
    
    def get_books_by_category(self, category):
        """Get all books in a specific category"""
        self.db.connect()
        data = self.db.fetch_all(
            "SELECT * FROM books WHERE category = ? ORDER BY title",
            (category,)
        )
        self.db.disconnect()
        
        return [Book.from_tuple(row) for row in data]
    
    def get_available_books(self):
        """Get all available books"""
        self.db.connect()
        data = self.db.fetch_all(
            "SELECT * FROM books WHERE available > 0 ORDER BY title"
        )
        self.db.disconnect()
        
        return [Book.from_tuple(row) for row in data]
    
    def update_availability(self, book_id, increment=True):
        """Update book availability (increment or decrement)"""
        self.db.connect()
        
        if increment:
            query = "UPDATE books SET available = available + 1 WHERE book_id = ?"
        else:
            query = "UPDATE books SET available = available - 1 WHERE book_id = ?"
        
        result = self.db.execute_query(query, (book_id,))
        self.db.disconnect()
        
        return result
