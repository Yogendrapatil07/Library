# 🚀 Quick Start Guide

## Installation (3 Simple Steps)

### Step 1: Install Python
Make sure Python 3.7+ is installed:
```bash
python --version
```

### Step 2: Install Dependencies
Open terminal/command prompt in the project folder:
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python main.py
```

## First Login
```
Username: admin
Password: admin123
```

## Quick Test Workflow

### 1️⃣ Add a Book (30 seconds)
- Click **Books** → **+ Add Book**
- Fill in:
  - Title: "The Great Gatsby"
  - Author: "F. Scott Fitzgerald"
  - ISBN: "978-0-7432-7356-5"
  - Category: "Fiction"
  - Quantity: 5
- Click **Save**

### 2️⃣ Register a Member (30 seconds)
- Click **Members** → **+ Add Member**
- Fill in:
  - Name: "John Doe"
  - Email: "john@example.com"
  - Phone: "1234567890"
  - Type: "Student"
- Click **Save**

### 3️⃣ Issue a Book (15 seconds)
- Click **Issue/Return** → **Issue Book** tab
- Select the book from dropdown
- Select the member from dropdown
- Click **Issue Book**
- ✅ Book is now issued with a 14-day due date!

### 4️⃣ View Dashboard (5 seconds)
- Click **Dashboard**
- See all statistics updated in real-time!

### 5️⃣ Return a Book (15 seconds)
- Click **Issue/Return** → **Return Book** tab
- Select the transaction
- Click **Return Selected Book**
- ✅ Book returned (fine calculated if overdue)

### 6️⃣ Generate Reports (10 seconds)
- Click **Reports**
- View summary, categories, or popular books
- Export data to CSV

## Tips & Tricks

### 🔍 Search
- Use search bars in Books and Members sections
- Search by any field (title, author, ISBN, name, email)

### 📊 Dashboard
- View real-time statistics
- Monitor overdue books
- Track library usage

### 📁 Export Data
- Go to Reports → Export Data
- Export books, members, or transactions to CSV
- Open in Excel for further analysis

### ⚙️ Customize
- Edit `config.py` to change:
  - Fine amount per day
  - Loan period
  - Max books per member
  - Categories and member types

## Keyboard Shortcuts

- **Enter** on login screen = Submit login
- **Esc** = Close dialogs
- Use **Tab** to navigate between fields

## Common Operations

| Operation | Time | Steps |
|-----------|------|-------|
| Add Book | 30s | Books → Add → Fill → Save |
| Add Member | 30s | Members → Add → Fill → Save |
| Issue Book | 15s | Issue/Return → Issue → Select → Issue |
| Return Book | 15s | Issue/Return → Return → Select → Return |
| View Reports | 5s | Reports → Choose Tab |

## Troubleshooting

### Can't install dependencies?
```bash
# Try with pip3
pip3 install -r requirements.txt

# Or with python -m pip
python -m pip install -r requirements.txt
```

### Application crashes?
1. Delete `library.db` file
2. Restart the application
3. Database will be recreated

### GUI looks strange?
```bash
# Update customtkinter
pip install --upgrade customtkinter
```

## Sample Data for Testing

### Books to Add:
1. "To Kill a Mockingbird" by Harper Lee (Fiction)
2. "1984" by George Orwell (Fiction)
3. "A Brief History of Time" by Stephen Hawking (Science)
4. "Clean Code" by Robert Martin (Technology)

### Members to Add:
1. Alice Smith - alice@example.com - Student
2. Bob Johnson - bob@example.com - Faculty
3. Carol Williams - carol@example.com - Staff

## Next Steps

✅ Add 5-10 books
✅ Register 3-5 members
✅ Practice issuing and returning
✅ Explore all menu options
✅ Try search functionality
✅ Generate and export reports

## Need Help?

- Read the full **README.md**
- Check **config.py** for settings
- Review code comments for details

---

**Ready to manage your library like a pro! 📚**
