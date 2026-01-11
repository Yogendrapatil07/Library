"""
Reports Module
Generate various reports for library statistics
"""

from datetime import datetime
from db import Database
import config
import csv

class ReportGenerator:
    """Generates various library reports"""
    
    def __init__(self):
        self.db = Database()
    
    def get_total_books(self):
        """Get total number of books in library"""
        self.db.connect()
        result = self.db.fetch_one("SELECT COUNT(*), SUM(quantity) FROM books")
        self.db.disconnect()
        
        if result:
            return {
                'unique_books': result[0] or 0,
                'total_copies': result[1] or 0
            }
        return {'unique_books': 0, 'total_copies': 0}
    
    def get_available_books_count(self):
        """Get count of available books"""
        self.db.connect()
        result = self.db.fetch_one("SELECT SUM(available) FROM books")
        self.db.disconnect()
        
        return result[0] if result and result[0] else 0
    
    def get_issued_books_count(self):
        """Get count of currently issued books"""
        self.db.connect()
        result = self.db.fetch_one(
            "SELECT COUNT(*) FROM transactions WHERE status = 'Issued'"
        )
        self.db.disconnect()
        
        return result[0] if result else 0
    
    def get_total_members(self):
        """Get total number of members"""
        self.db.connect()
        result = self.db.fetch_one("SELECT COUNT(*) FROM members")
        self.db.disconnect()
        
        return result[0] if result else 0
    
    def get_active_members_count(self):
        """Get count of active members"""
        self.db.connect()
        result = self.db.fetch_one(
            "SELECT COUNT(*) FROM members WHERE status = 'Active'"
        )
        self.db.disconnect()
        
        return result[0] if result else 0
    
    def get_overdue_books_count(self):
        """Get count of overdue books"""
        self.db.connect()
        current_date = datetime.now().strftime(config.DATE_FORMAT)
        result = self.db.fetch_one(
            "SELECT COUNT(*) FROM transactions WHERE status = 'Issued' AND due_date < ?",
            (current_date,)
        )
        self.db.disconnect()
        
        return result[0] if result else 0
    
    def get_total_fines_collected(self):
        """Get total fines collected"""
        self.db.connect()
        result = self.db.fetch_one("SELECT SUM(fine) FROM transactions WHERE fine > 0")
        self.db.disconnect()
        
        return result[0] if result and result[0] else 0
    
    def get_category_wise_books(self):
        """Get book count by category"""
        self.db.connect()
        data = self.db.fetch_all(
            "SELECT category, COUNT(*), SUM(quantity) FROM books GROUP BY category"
        )
        self.db.disconnect()
        
        return data
    
    def get_most_issued_books(self, limit=10):
        """Get most frequently issued books"""
        self.db.connect()
        
        query = """
            SELECT b.title, b.author, COUNT(*) as issue_count
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            GROUP BY t.book_id
            ORDER BY issue_count DESC
            LIMIT ?
        """
        
        data = self.db.fetch_all(query, (limit,))
        self.db.disconnect()
        
        return data
    
    def get_member_type_statistics(self):
        """Get member statistics by type"""
        self.db.connect()
        data = self.db.fetch_all(
            "SELECT member_type, COUNT(*) FROM members GROUP BY member_type"
        )
        self.db.disconnect()
        
        return data
    
    def generate_summary_report(self):
        """Generate a comprehensive summary report"""
        books_info = self.get_total_books()
        
        report = {
            'Total Books (Unique)': books_info['unique_books'],
            'Total Copies': books_info['total_copies'],
            'Available Books': self.get_available_books_count(),
            'Currently Issued': self.get_issued_books_count(),
            'Total Members': self.get_total_members(),
            'Active Members': self.get_active_members_count(),
            'Overdue Books': self.get_overdue_books_count(),
            'Total Fines Collected': f"₹{self.get_total_fines_collected():.2f}",
            'Generated On': datetime.now().strftime(config.DATETIME_FORMAT)
        }
        
        return report
    
    def export_books_to_csv(self, filename="books_report.csv"):
        """Export all books to CSV file"""
        self.db.connect()
        books = self.db.fetch_all("SELECT * FROM books ORDER BY title")
        self.db.disconnect()
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Book ID', 'Title', 'Author', 'ISBN', 'Category', 
                               'Quantity', 'Available', 'Added Date'])
                writer.writerows(books)
            return True, f"Books exported to {filename}"
        except Exception as e:
            return False, f"Error exporting: {str(e)}"
    
    def export_members_to_csv(self, filename="members_report.csv"):
        """Export all members to CSV file"""
        self.db.connect()
        members = self.db.fetch_all("SELECT * FROM members ORDER BY name")
        self.db.disconnect()
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Member ID', 'Name', 'Email', 'Phone', 
                               'Member Type', 'Registration Date', 'Status'])
                writer.writerows(members)
            return True, f"Members exported to {filename}"
        except Exception as e:
            return False, f"Error exporting: {str(e)}"
    
    def export_transactions_to_csv(self, filename="transactions_report.csv"):
        """Export all transactions to CSV file"""
        self.db.connect()
        
        query = """
            SELECT t.transaction_id, b.title, m.name, t.issue_date, 
                   t.due_date, t.return_date, t.fine, t.status
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            ORDER BY t.issue_date DESC
        """
        
        transactions = self.db.fetch_all(query)
        self.db.disconnect()
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Transaction ID', 'Book Title', 'Member Name', 
                               'Issue Date', 'Due Date', 'Return Date', 'Fine', 'Status'])
                writer.writerows(transactions)
            return True, f"Transactions exported to {filename}"
        except Exception as e:
            return False, f"Error exporting: {str(e)}"
