"""
Member Manager Module
Handles all member-related operations: register, update, delete, search
"""

from db import Database
from models import Member

class MemberManager:
    """Manages all member operations"""
    
    def __init__(self):
        self.db = Database()
    
    def add_member(self, member):
        """Register a new member"""
        self.db.connect()
        
        # Check if email already exists
        existing = self.db.fetch_one(
            "SELECT * FROM members WHERE email = ?",
            (member.email,)
        )
        
        if existing:
            self.db.disconnect()
            return False, "Member with this email already exists!"
        
        query = """
            INSERT INTO members (name, email, phone, member_type, status)
            VALUES (?, ?, ?, ?, ?)
        """
        result = self.db.execute_query(
            query,
            (member.name, member.email, member.phone, member.member_type, member.status)
        )
        
        self.db.disconnect()
        
        if result:
            return True, "Member registered successfully!"
        return False, "Failed to register member!"
    
    def update_member(self, member):
        """Update an existing member"""
        self.db.connect()
        
        query = """
            UPDATE members 
            SET name = ?, email = ?, phone = ?, member_type = ?, status = ?
            WHERE member_id = ?
        """
        result = self.db.execute_query(
            query,
            (member.name, member.email, member.phone, 
             member.member_type, member.status, member.member_id)
        )
        
        self.db.disconnect()
        
        if result:
            return True, "Member updated successfully!"
        return False, "Failed to update member!"
    
    def delete_member(self, member_id):
        """Delete a member"""
        self.db.connect()
        
        # Check if member has any issued books
        issued = self.db.fetch_one(
            "SELECT * FROM transactions WHERE member_id = ? AND status = 'Issued'",
            (member_id,)
        )
        
        if issued:
            self.db.disconnect()
            return False, "Cannot delete! Member has issued books."
        
        result = self.db.execute_query(
            "DELETE FROM members WHERE member_id = ?",
            (member_id,)
        )
        
        self.db.disconnect()
        
        if result:
            return True, "Member deleted successfully!"
        return False, "Failed to delete member!"
    
    def get_member_by_id(self, member_id):
        """Get member details by ID"""
        self.db.connect()
        data = self.db.fetch_one(
            "SELECT * FROM members WHERE member_id = ?",
            (member_id,)
        )
        self.db.disconnect()
        
        return Member.from_tuple(data) if data else None
    
    def get_member_by_email(self, email):
        """Get member details by email"""
        self.db.connect()
        data = self.db.fetch_one(
            "SELECT * FROM members WHERE email = ?",
            (email,)
        )
        self.db.disconnect()
        
        return Member.from_tuple(data) if data else None
    
    def get_all_members(self):
        """Get all members"""
        self.db.connect()
        data = self.db.fetch_all("SELECT * FROM members ORDER BY name")
        self.db.disconnect()
        
        return [Member.from_tuple(row) for row in data]
    
    def search_members(self, search_term):
        """Search members by name, email, or phone"""
        self.db.connect()
        
        query = """
            SELECT * FROM members 
            WHERE name LIKE ? OR email LIKE ? OR phone LIKE ?
            ORDER BY name
        """
        params = (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%")
        
        data = self.db.fetch_all(query, params)
        self.db.disconnect()
        
        return [Member.from_tuple(row) for row in data]
    
    def get_active_members(self):
        """Get all active members"""
        self.db.connect()
        data = self.db.fetch_all(
            "SELECT * FROM members WHERE status = 'Active' ORDER BY name"
        )
        self.db.disconnect()
        
        return [Member.from_tuple(row) for row in data]
    
    def get_member_borrowing_history(self, member_id):
        """Get borrowing history of a member"""
        self.db.connect()
        
        query = """
            SELECT t.*, b.title, b.author, b.isbn
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            WHERE t.member_id = ?
            ORDER BY t.issue_date DESC
        """
        
        data = self.db.fetch_all(query, (member_id,))
        self.db.disconnect()
        
        return data
    
    def get_issued_books_count(self, member_id):
        """Get count of currently issued books for a member"""
        self.db.connect()
        
        data = self.db.fetch_one(
            "SELECT COUNT(*) FROM transactions WHERE member_id = ? AND status = 'Issued'",
            (member_id,)
        )
        
        self.db.disconnect()
        
        return data[0] if data else 0
