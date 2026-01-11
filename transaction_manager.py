"""
Transaction Manager Module
Handles book issue and return operations
"""

from datetime import datetime
from db import Database
from models import Transaction
from book_manager import BookManager
from member_manager import MemberManager
import config

class TransactionManager:
    """Manages book issue and return transactions"""
    
    def __init__(self):
        self.db = Database()
        self.book_manager = BookManager()
        self.member_manager = MemberManager()
    
    def issue_book(self, book_id, member_id):
        """Issue a book to a member"""
        # Check if book is available
        book = self.book_manager.get_book_by_id(book_id)
        if not book or book.available <= 0:
            return False, "Book is not available!"
        
        # Check member status
        member = self.member_manager.get_member_by_id(member_id)
        if not member or member.status != 'Active':
            return False, "Member is not active!"
        
        # Check if member has reached max book limit
        issued_count = self.member_manager.get_issued_books_count(member_id)
        if issued_count >= config.MAX_BOOKS_PER_MEMBER:
            return False, f"Member has already issued maximum {config.MAX_BOOKS_PER_MEMBER} books!"
        
        # Create transaction
        transaction = Transaction(
            book_id=book_id,
            member_id=member_id
        )
        
        self.db.connect()
        
        query = """
            INSERT INTO transactions (book_id, member_id, issue_date, due_date, status)
            VALUES (?, ?, ?, ?, ?)
        """
        result = self.db.execute_query(
            query,
            (transaction.book_id, transaction.member_id, 
             transaction.issue_date, transaction.due_date, transaction.status)
        )
        
        self.db.disconnect()
        
        if result:
            # Update book availability
            self.book_manager.update_availability(book_id, increment=False)
            return True, f"Book issued successfully! Due date: {transaction.due_date}"
        
        return False, "Failed to issue book!"
    
    def return_book(self, transaction_id):
        """Return a book"""
        transaction = self.get_transaction_by_id(transaction_id)
        
        if not transaction:
            return False, "Transaction not found!", 0
        
        if transaction.status == 'Returned':
            return False, "Book already returned!", 0
        
        # Set return date and calculate fine
        transaction.return_date = datetime.now().strftime(config.DATE_FORMAT)
        fine = transaction.calculate_fine()
        
        self.db.connect()
        
        query = """
            UPDATE transactions 
            SET return_date = ?, fine = ?, status = 'Returned'
            WHERE transaction_id = ?
        """
        result = self.db.execute_query(
            query,
            (transaction.return_date, fine, transaction_id)
        )
        
        self.db.disconnect()
        
        if result:
            # Update book availability
            self.book_manager.update_availability(transaction.book_id, increment=True)
            
            if fine > 0:
                return True, f"Book returned! Fine: ₹{fine}", fine
            else:
                return True, "Book returned successfully!", 0
        
        return False, "Failed to return book!", 0
    
    def get_transaction_by_id(self, transaction_id):
        """Get transaction details by ID"""
        self.db.connect()
        data = self.db.fetch_one(
            "SELECT * FROM transactions WHERE transaction_id = ?",
            (transaction_id,)
        )
        self.db.disconnect()
        
        return Transaction.from_tuple(data) if data else None
    
    def get_all_transactions(self):
        """Get all transactions"""
        self.db.connect()
        
        query = """
            SELECT t.*, b.title, b.author, m.name, m.email
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            ORDER BY t.issue_date DESC
        """
        
        data = self.db.fetch_all(query)
        self.db.disconnect()
        
        return data
    
    def get_issued_transactions(self):
        """Get all currently issued books"""
        self.db.connect()
        
        query = """
            SELECT t.*, b.title, b.author, b.isbn, m.name, m.email, m.phone
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            WHERE t.status = 'Issued'
            ORDER BY t.due_date
        """
        
        data = self.db.fetch_all(query)
        self.db.disconnect()
        
        return data
    
    def get_overdue_transactions(self):
        """Get all overdue books"""
        self.db.connect()
        
        current_date = datetime.now().strftime(config.DATE_FORMAT)
        
        query = """
            SELECT t.*, b.title, b.author, m.name, m.email, m.phone
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            WHERE t.status = 'Issued' AND t.due_date < ?
            ORDER BY t.due_date
        """
        
        data = self.db.fetch_all(query, (current_date,))
        self.db.disconnect()
        
        return data
    
    def search_transactions(self, search_term):
        """Search transactions by book title or member name"""
        self.db.connect()
        
        query = """
            SELECT t.*, b.title, b.author, m.name, m.email
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            WHERE b.title LIKE ? OR m.name LIKE ?
            ORDER BY t.issue_date DESC
        """
        
        params = (f"%{search_term}%", f"%{search_term}%")
        data = self.db.fetch_all(query, params)
        self.db.disconnect()
        
        return data
