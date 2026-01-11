"""
Data models for Library Automation System
Contains class definitions for Book, Member, and Transaction
"""

from datetime import datetime, timedelta
import config

class Book:
    """Book model class"""
    
    def __init__(self, book_id=None, title="", author="", isbn="", 
                 category="", quantity=1, available=1, added_date=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.category = category
        self.quantity = quantity
        self.available = available
        self.added_date = added_date or datetime.now().strftime(config.DATE_FORMAT)
    
    def to_dict(self):
        """Convert book object to dictionary"""
        return {
            'book_id': self.book_id,
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'category': self.category,
            'quantity': self.quantity,
            'available': self.available,
            'added_date': self.added_date
        }
    
    @staticmethod
    def from_tuple(data):
        """Create Book object from database tuple"""
        if data:
            return Book(
                book_id=data[0],
                title=data[1],
                author=data[2],
                isbn=data[3],
                category=data[4],
                quantity=data[5],
                available=data[6],
                added_date=data[7]
            )
        return None
    
    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"


class Member:
    """Member model class"""
    
    def __init__(self, member_id=None, name="", email="", phone="",
                 member_type="", registration_date=None, status="Active"):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.member_type = member_type
        self.registration_date = registration_date or datetime.now().strftime(config.DATE_FORMAT)
        self.status = status
    
    def to_dict(self):
        """Convert member object to dictionary"""
        return {
            'member_id': self.member_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'member_type': self.member_type,
            'registration_date': self.registration_date,
            'status': self.status
        }
    
    @staticmethod
    def from_tuple(data):
        """Create Member object from database tuple"""
        if data:
            return Member(
                member_id=data[0],
                name=data[1],
                email=data[2],
                phone=data[3],
                member_type=data[4],
                registration_date=data[5],
                status=data[6]
            )
        return None
    
    def __str__(self):
        return f"{self.name} ({self.member_type}) - {self.email}"


class Transaction:
    """Transaction model class for book issue/return"""
    
    def __init__(self, transaction_id=None, book_id=None, member_id=None,
                 issue_date=None, due_date=None, return_date=None,
                 fine=0, status="Issued"):
        self.transaction_id = transaction_id
        self.book_id = book_id
        self.member_id = member_id
        self.issue_date = issue_date or datetime.now().strftime(config.DATE_FORMAT)
        self.due_date = due_date or (datetime.now() + timedelta(days=config.DEFAULT_LOAN_PERIOD)).strftime(config.DATE_FORMAT)
        self.return_date = return_date
        self.fine = fine
        self.status = status
    
    def calculate_fine(self):
        """Calculate fine for overdue books"""
        if self.return_date:
            return_dt = datetime.strptime(self.return_date, config.DATE_FORMAT)
        else:
            return_dt = datetime.now()
        
        due_dt = datetime.strptime(self.due_date, config.DATE_FORMAT)
        
        if return_dt > due_dt:
            days_late = (return_dt - due_dt).days
            self.fine = days_late * config.FINE_PER_DAY
        else:
            self.fine = 0
        
        return self.fine
    
    def to_dict(self):
        """Convert transaction object to dictionary"""
        return {
            'transaction_id': self.transaction_id,
            'book_id': self.book_id,
            'member_id': self.member_id,
            'issue_date': self.issue_date,
            'due_date': self.due_date,
            'return_date': self.return_date,
            'fine': self.fine,
            'status': self.status
        }
    
    @staticmethod
    def from_tuple(data):
        """Create Transaction object from database tuple"""
        if data:
            return Transaction(
                transaction_id=data[0],
                book_id=data[1],
                member_id=data[2],
                issue_date=data[3],
                due_date=data[4],
                return_date=data[5],
                fine=data[6],
                status=data[7]
            )
        return None
    
    def __str__(self):
        return f"Transaction #{self.transaction_id} - Book ID: {self.book_id}, Member ID: {self.member_id}"
