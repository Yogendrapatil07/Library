"""
Authentication Module
Handles user login and authentication
"""

from db import Database
import config

class Authentication:
    """Handles user authentication"""
    
    def __init__(self):
        self.db = Database()
        self.current_user = None
        self.current_role = None
    
    def login(self, username, password):
        """Authenticate user login"""
        self.db.connect()
        
        query = "SELECT * FROM users WHERE username = ? AND password = ?"
        user = self.db.fetch_one(query, (username, password))
        
        self.db.disconnect()
        
        if user:
            self.current_user = user[1]  # username
            self.current_role = user[3]  # role
            return True, f"Welcome, {self.current_user}!"
        
        return False, "Invalid username or password!"
    
    def logout(self):
        """Logout current user"""
        self.current_user = None
        self.current_role = None
    
    def is_authenticated(self):
        """Check if user is authenticated"""
        return self.current_user is not None
    
    def is_admin(self):
        """Check if current user is admin"""
        return self.current_role == "Admin"
    
    def get_current_user(self):
        """Get current logged-in user"""
        return self.current_user
    
    def get_current_role(self):
        """Get current user role"""
        return self.current_role
    
    def register_user(self, username, password, role="User"):
        """Register a new user"""
        self.db.connect()
        
        # Check if username already exists
        existing = self.db.fetch_one(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        )
        
        if existing:
            self.db.disconnect()
            return False, "Username already exists!"
        
        query = "INSERT INTO users (username, password, role) VALUES (?, ?, ?)"
        result = self.db.execute_query(query, (username, password, role))
        
        self.db.disconnect()
        
        if result:
            return True, "User registered successfully!"
        
        return False, "Failed to register user!"
    
    def change_password(self, username, old_password, new_password):
        """Change user password"""
        self.db.connect()
        
        # Verify old password
        user = self.db.fetch_one(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, old_password)
        )
        
        if not user:
            self.db.disconnect()
            return False, "Invalid current password!"
        
        # Update password
        query = "UPDATE users SET password = ? WHERE username = ?"
        result = self.db.execute_query(query, (new_password, username))
        
        self.db.disconnect()
        
        if result:
            return True, "Password changed successfully!"
        
        return False, "Failed to change password!"
