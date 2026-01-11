# 🌐 Library Automation System - Web Version

A modern, web-based Library Management System built with Flask and Bootstrap 5.

## ✨ Features

- **Responsive Design** - Works on desktop, tablet, and mobile
- **Modern UI** - Bootstrap 5 with custom styling
- **User Authentication** - Secure login system
- **Real-time Dashboard** - Statistics and quick actions
- **Full CRUD Operations** - Books, members, and transactions
- **Search & Filter** - Find books and members quickly
- **Reports & Analytics** - Comprehensive reporting with CSV export
- **Overdue Tracking** - Monitor late returns with automatic fine calculation

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install Flask
```

### 2. Run the Web Application
```bash
python app.py
```

### 3. Access in Browser
```
http://localhost:5000
```

### 4. Login
```
Username: admin
Password: admin123
```

## 📱 Pages

### Dashboard
- **URL**: `/dashboard`
- Real-time statistics
- Quick action buttons
- Color-coded stat cards

### Books Management
- **URL**: `/books`
- Add/Edit/Delete books
- Search by title, author, ISBN
- Filter by category
- View availability status

### Members Management
- **URL**: `/members`
- Register new members
- Update member details
- View borrowing history
- Search functionality

### Transactions
- **Issue Book**: `/transactions/issue`
- **Issued Books**: `/transactions/issued`
- **Overdue Books**: `/transactions/overdue`
- Return books with fine calculation

### Reports
- **URL**: `/reports`
- Summary statistics
- Category-wise analysis
- Most issued books
- Export to CSV

## 🎨 UI Components

- **Navbar** - Responsive navigation with dropdown menus
- **Cards** - Modern card-based layouts
- **Tables** - Sortable, responsive data tables
- **Forms** - Clean, validated input forms
- **Alerts** - Flash messages for user feedback
- **Badges** - Status indicators and labels

## 📊 Features in Detail

### Book Operations
- Add books with ISBN, author, category
- Track quantity and available copies
- Prevent deletion of issued books
- Category-based filtering

### Member Operations
- Register with email (unique)
- Member types: Student, Faculty, Staff, Public
- Active/Inactive status management
- Complete borrowing history

### Issue/Return System
- Issue books for 14-day period
- Automatic due date calculation
- Return with fine calculation (₹5/day)
- Overdue book alerts
- Member book limit (3 books)

### Reports & Export
- Dashboard with 8 key metrics
- Category distribution analysis
- Popular books ranking
- Export books/members/transactions to CSV

## 🔧 Configuration

Edit `config.py`:
```python
FINE_PER_DAY = 5              # Fine amount
DEFAULT_LOAN_PERIOD = 14      # Days
MAX_BOOKS_PER_MEMBER = 3      # Limit
```

## 📂 Project Structure

```
Library-Automation-System/
├── app.py                     # Flask application
├── templates/                 # HTML templates
│   ├── base.html             # Base template
│   ├── login.html            # Login page
│   ├── dashboard.html        # Dashboard
│   ├── books.html            # Books listing
│   ├── book_form.html        # Add/Edit book
│   ├── members.html          # Members listing
│   ├── member_form.html      # Add/Edit member
│   ├── member_history.html   # Borrowing history
│   ├── issue_book.html       # Issue book form
│   ├── issued_books.html     # Issued books list
│   ├── overdue_books.html    # Overdue list
│   └── reports.html          # Reports page
└── static/
    └── css/
        └── style.css         # Custom styles
```

## 🔐 Security

- Session-based authentication
- Login required decorator
- CSRF protection (Flask built-in)
- SQL injection prevention (parameterized queries)

**Note**: For production:
- Change `app.secret_key`
- Use environment variables
- Enable HTTPS
- Hash passwords (bcrypt)
- Add rate limiting

## 🌟 Advantages Over Desktop Version

1. **No Installation** - Access from any device with a browser
2. **Multi-user** - Multiple librarians can use simultaneously
3. **Remote Access** - Manage library from anywhere
4. **Cross-platform** - Works on Windows, Mac, Linux, mobile
5. **Easy Updates** - Update once, affects all users
6. **Responsive** - Adapts to any screen size

## 🎯 Use Cases

- **Small Libraries** - School, college, community libraries
- **Office Libraries** - Corporate book management
- **Home Libraries** - Personal book collections
- **Reading Clubs** - Manage shared book collections

## 🔄 API Endpoints

### Authentication
- `GET /login` - Login page
- `POST /login` - Login action
- `GET /logout` - Logout

### Dashboard
- `GET /dashboard` - Dashboard view

### Books
- `GET /books` - List all books
- `GET /books/add` - Add book form
- `POST /books/add` - Create book
- `GET /books/edit/<id>` - Edit book form
- `POST /books/edit/<id>` - Update book
- `GET /books/delete/<id>` - Delete book

### Members
- `GET /members` - List all members
- `GET /members/add` - Add member form
- `POST /members/add` - Create member
- `GET /members/edit/<id>` - Edit member form
- `POST /members/edit/<id>` - Update member
- `GET /members/delete/<id>` - Delete member
- `GET /members/history/<id>` - View history

### Transactions
- `GET /transactions/issue` - Issue book form
- `POST /transactions/issue` - Issue book
- `GET /transactions/issued` - Issued books list
- `GET /transactions/overdue` - Overdue books list
- `GET /transactions/return/<id>` - Return book

### Reports
- `GET /reports` - Reports page
- `GET /reports/export/<type>` - Export to CSV

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Use different port
python app.py --port 5001
```

### Can't Access from Other Devices
```python
# In app.py, ensure:
app.run(host='0.0.0.0', port=5000)
```

### Database Errors
```bash
# Delete database and restart
rm library.db
python app.py
```

## 📝 Development

### Add New Feature
1. Add route in `app.py`
2. Create template in `templates/`
3. Update navbar in `base.html`
4. Add styling in `style.css`

### Debug Mode
Flask runs in debug mode by default. Changes auto-reload.

## 🚀 Deployment

### Local Network
Already accessible at `http://localhost:5000`

### Cloud Deployment
Can be deployed to:
- Heroku
- PythonAnywhere
- AWS
- DigitalOcean
- Vercel

## 📞 Support

- Desktop version: Run `python main.py`
- Web version: Run `python app.py`
- Sample data: Run `python sample_data.py`

---

**Made with ❤️ using Flask & Bootstrap**
