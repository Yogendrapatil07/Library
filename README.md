# 📚 Library Automation System

A comprehensive, user-friendly Library Management System built with Python that digitizes and automates traditional library operations.

## ✨ Features

### 🔐 User Authentication
- Secure admin login system
- User role management
- Password protection

### 📖 Book Management
- **Add/Edit/Delete** books with complete details
- Track book availability and quantity
- **Search functionality** by title, author, or ISBN
- **Category-based organization** (Fiction, Science, Technology, etc.)
- View all books in a modern table interface

### 👥 Member Management
- **Register new members** with detailed information
- Update member details and status
- **Search members** by name, email, or phone
- View complete **borrowing history**
- Different member types (Student, Faculty, Staff, Public)

### 📋 Issue & Return System
- **Issue books** to active members
- **Return books** with automatic fine calculation
- Track issue dates, due dates, and return dates
- **Fine calculation**: ₹5 per day for overdue books
- View all currently issued books
- **Overdue books monitoring** with alerts

### 📊 Reports & Analytics
- **Dashboard** with key statistics
- **Summary reports** with total books, members, and transactions
- **Category-wise book distribution**
- **Most issued books** ranking
- **Member statistics** by type
- **Export data** to CSV for further analysis

### 🎨 Modern User Interface
- Built with **CustomTkinter** for modern look
- Dark mode interface
- Intuitive navigation with sidebar menu
- Responsive table views with scrolling
- Dialog-based forms for data entry

## 🛠️ Tech Stack

- **Language**: Python 3.7+
- **GUI Framework**: CustomTkinter
- **Database**: SQLite3
- **Architecture**: Object-Oriented Programming (OOP)

## 📁 Project Structure

```
Library-Automation-System/
├── main.py                    # Main entry point
├── config.py                  # Configuration settings
├── db.py                      # Database operations
├── models.py                  # Data models (Book, Member, Transaction)
├── auth.py                    # Authentication module
├── book_manager.py            # Book operations
├── member_manager.py          # Member operations
├── transaction_manager.py     # Issue/Return operations
├── reports.py                 # Report generation
├── gui.py                     # Main GUI module
├── gui_transactions.py        # Transactions GUI
├── gui_reports.py             # Reports GUI
├── requirements.txt           # Dependencies
├── library.db                 # Database (auto-created)
└── README.md                  # Documentation
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher installed on your system

### Step 1: Clone or Download
```bash
# If you have git
git clone <repository-url>
cd Library-Automation-System

# Or simply extract the downloaded ZIP file
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python main.py
```

## 📝 Usage Guide

### First Time Login
```
Username: admin
Password: admin123
```

### Adding a Book
1. Navigate to **Books** section
2. Click **+ Add Book** button
3. Fill in the details:
   - Title
   - Author
   - ISBN (must be unique)
   - Category
   - Quantity
4. Click **Save**

### Registering a Member
1. Navigate to **Members** section
2. Click **+ Add Member** button
3. Fill in member details:
   - Name
   - Email (must be unique)
   - Phone
   - Member Type
4. Click **Save**

### Issuing a Book
1. Navigate to **Issue/Return** section
2. Go to **Issue Book** tab
3. Select a book from dropdown
4. Select a member from dropdown
5. Click **Issue Book**
   - Due date is automatically set to 14 days from issue date

### Returning a Book
1. Navigate to **Issue/Return** section
2. Go to **Return Book** tab
3. Search for the transaction (by book name or member name)
4. Select the transaction from the list
5. Click **Return Selected Book**
   - Fine is automatically calculated if overdue

### Generating Reports
1. Navigate to **Reports** section
2. Choose from various report types:
   - **Summary**: Overview of library statistics
   - **By Category**: Books organized by category
   - **Popular Books**: Most frequently issued books
   - **Export Data**: Export to CSV files

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Fine per day for overdue books
FINE_PER_DAY = 5

# Default loan period in days
DEFAULT_LOAN_PERIOD = 14

# Maximum books per member
MAX_BOOKS_PER_MEMBER = 3

# Book categories
BOOK_CATEGORIES = ["Fiction", "Non-Fiction", "Science", ...]

# Member types
MEMBER_TYPES = ["Student", "Faculty", "Staff", "Public"]
```

## 🎯 Key Features Explained

### Automatic Fine Calculation
- System calculates fines based on days overdue
- Fine rate: ₹5 per day (configurable)
- Fine is displayed when returning a book

### Smart Search
- Search books by title, author, or ISBN
- Search members by name, email, or phone
- Filter books by category

### Data Validation
- Unique ISBN for books
- Unique email for members
- Cannot delete books that are currently issued
- Cannot delete members with issued books
- Member book limit enforcement

### Database Management
- SQLite database automatically created on first run
- All data persisted locally
- Referential integrity maintained

## 🔧 Troubleshooting

### Application won't start
```bash
# Ensure dependencies are installed
pip install --upgrade customtkinter

# Check Python version
python --version  # Should be 3.7+
```

### Database errors
- Delete `library.db` file and restart
- Database will be recreated automatically

### GUI not displaying correctly
```bash
# Update customtkinter
pip install --upgrade customtkinter
```

## 📊 Database Schema

### Tables

**books**
- book_id (Primary Key)
- title, author, isbn
- category, quantity, available
- added_date

**members**
- member_id (Primary Key)
- name, email, phone
- member_type, status
- registration_date

**transactions**
- transaction_id (Primary Key)
- book_id, member_id (Foreign Keys)
- issue_date, due_date, return_date
- fine, status

**users**
- user_id (Primary Key)
- username, password, role
- created_date

## 🎨 Screenshots

The application features:
- Modern dark-themed interface
- Clean navigation sidebar
- Responsive data tables
- User-friendly forms
- Real-time statistics dashboard

## 🔒 Security Note

⚠️ **Important**: This is a demonstration/educational project. In production:
- Implement proper password hashing (bcrypt, argon2)
- Add input validation and sanitization
- Implement proper session management
- Use environment variables for sensitive data
- Add backup and recovery features

## 🚀 Future Enhancements

Potential features for future versions:
- Email notifications for overdue books
- Barcode scanner integration
- Advanced search with filters
- Book reservation system
- Multiple copies management
- Fine payment tracking
- Data backup and restore
- Multi-user roles and permissions
- Book recommendations
- Reading statistics

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Development

### Code Structure
- **Modular design**: Separate files for each functionality
- **OOP principles**: Classes for Book, Member, Transaction
- **Clean architecture**: Separation of concerns
- **Well-commented**: Extensive inline documentation

### Contributing
Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📞 Support

For issues or questions:
1. Check this README
2. Review the code comments
3. Check the configuration in `config.py`

## ⭐ Acknowledgments

Built with:
- Python
- CustomTkinter (Modern GUI library)
- SQLite3 (Database)

---

**Made with ❤️ for libraries everywhere**

Happy Library Management! 📚✨
