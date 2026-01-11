"""
Configuration file for Library Automation System
Contains all system-wide settings and constants
"""

# Database Configuration
DATABASE_NAME = "library.db"

# Fine Configuration (per day in INR/USD)
FINE_PER_DAY = 5

# Loan Period (in days)
DEFAULT_LOAN_PERIOD = 14

# Admin Credentials (In production, hash these passwords)
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

# Application Settings
APP_NAME = "Library Automation System"
APP_VERSION = "1.0.0"

# Date Format
DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

# Book Categories
BOOK_CATEGORIES = [
    "Fiction",
    "Non-Fiction",
    "Science",
    "Technology",
    "History",
    "Biography",
    "Children",
    "Reference",
    "Comics",
    "Other"
]

# Member Types
MEMBER_TYPES = [
    "Student",
    "Faculty",
    "Staff",
    "Public"
]

# Max books that can be issued to a member
MAX_BOOKS_PER_MEMBER = 3
