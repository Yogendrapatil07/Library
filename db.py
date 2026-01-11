"""
Database module for Library Automation System
Handles all database operations and table creation
"""

import sqlite3
from datetime import datetime
import config

class Database:
    """Database handler class for SQLite operations"""
    
    def __init__(self, db_name=config.DATABASE_NAME):
        """Initialize database connection"""
        self.db_name = db_name
        self.connection = None
        self.cursor = None
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = sqlite3.connect(self.db_name)
            self.cursor = self.connection.cursor()
            return True
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
    
    def create_tables(self):
        """Create all necessary tables for the library system"""
        try:
            # Books table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    isbn TEXT UNIQUE NOT NULL,
                    category TEXT NOT NULL,
                    quantity INTEGER DEFAULT 1,
                    available INTEGER DEFAULT 1,
                    added_date TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Members table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS members (
                    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT NOT NULL,
                    member_type TEXT NOT NULL,
                    registration_date TEXT DEFAULT CURRENT_TIMESTAMP,
                    status TEXT DEFAULT 'Active'
                )
            """)
            
            # Transactions table (Issue/Return)
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER NOT NULL,
                    member_id INTEGER NOT NULL,
                    issue_date TEXT NOT NULL,
                    due_date TEXT NOT NULL,
                    return_date TEXT,
                    fine REAL DEFAULT 0,
                    status TEXT DEFAULT 'Issued',
                    FOREIGN KEY (book_id) REFERENCES books (book_id),
                    FOREIGN KEY (member_id) REFERENCES members (member_id)
                )
            """)
            
            # Users table (for authentication)
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    role TEXT NOT NULL,
                    created_date TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            self.connection.commit()
            
            # Insert default admin if not exists
            self.cursor.execute("SELECT * FROM users WHERE username = ?", (config.ADMIN_USERNAME,))
            if not self.cursor.fetchone():
                self.cursor.execute(
                    "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                    (config.ADMIN_USERNAME, config.ADMIN_PASSWORD, "Admin")
                )
                self.connection.commit()
            
            return True
        except sqlite3.Error as e:
            print(f"Error creating tables: {e}")
            return False
    
    def execute_query(self, query, params=None):
        """Execute a query and return results"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            self.connection.commit()
            return True
        except sqlite3.Error as e:
            print(f"Query execution error: {e}")
            return False
    
    def fetch_all(self, query, params=None):
        """Fetch all results from a query"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Fetch error: {e}")
            return []
    
    def fetch_one(self, query, params=None):
        """Fetch one result from a query"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return self.cursor.fetchone()
        except sqlite3.Error as e:
            print(f"Fetch error: {e}")
            return None
    
    def get_last_insert_id(self):
        """Get the last inserted row ID"""
        return self.cursor.lastrowid

def initialize_database():
    """Initialize the database and create tables"""
    db = Database()
    if db.connect():
        if db.create_tables():
            print("Database initialized successfully!")
            db.disconnect()
            return True
    return False
