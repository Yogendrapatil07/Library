"""
Simplified Flask App - Testing Login
"""
from flask import Flask, render_template, request, redirect, session, flash
from db import Database, initialize_database

app = Flask(__name__)
app.secret_key = 'supersecretkey123456'
app.config['SESSION_TYPE'] = 'filesystem'

# Initialize database
initialize_database()

@app.route('/')
def index():
    if 'user' in session:
        return redirect('/dashboard')
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        print(f"\n=== LOGIN ATTEMPT ===")
        print(f"Username: '{username}'")
        print(f"Password: '{password}'")
        
        # Check credentials
        db = Database()
        db.connect()
        user = db.fetch_one("SELECT * FROM users WHERE username = ? AND password = ?", 
                           (username, password))
        db.disconnect()
        
        print(f"User found in DB: {user}")
        
        if user:
            session.clear()
            session['user'] = user[1]
            session['role'] = user[3]
            session.modified = True
            
            print(f"✓ Login successful!")
            print(f"Session user: {session.get('user')}")
            print(f"Session role: {session.get('role')}")
            
            return '''
            <html>
            <head>
                <meta http-equiv="refresh" content="0; url=/dashboard">
            </head>
            <body>
                <h2>Login Successful! Redirecting...</h2>
                <p>If not redirected, <a href="/dashboard">click here</a></p>
            </body>
            </html>
            '''
        else:
            print("✗ Login failed - Invalid credentials")
            return '''
            <html>
            <body>
                <h2 style="color: red;">Invalid credentials!</h2>
                <p><a href="/login">Try again</a></p>
            </body>
            </html>
            '''
    
    # GET request - show login form
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Login - Library System</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            .login-box {
                background: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 15px 25px rgba(0,0,0,0.3);
                width: 350px;
            }
            h2 {
                margin: 0 0 30px;
                text-align: center;
                color: #333;
            }
            .form-group {
                margin-bottom: 20px;
            }
            label {
                display: block;
                margin-bottom: 5px;
                color: #555;
                font-weight: bold;
            }
            input {
                width: 100%;
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 5px;
                font-size: 14px;
                box-sizing: border-box;
            }
            input:focus {
                border-color: #667eea;
                outline: none;
            }
            button {
                width: 100%;
                padding: 12px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
            }
            button:hover {
                opacity: 0.9;
            }
            .hint {
                text-align: center;
                margin-top: 20px;
                color: #888;
                font-size: 12px;
            }
        </style>
    </head>
    <body>
        <div class="login-box">
            <h2>📚 Library System</h2>
            <form method="POST" action="/login">
                <div class="form-group">
                    <label>Username</label>
                    <input type="text" name="username" value="admin" required autofocus>
                </div>
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" value="admin123" required>
                </div>
                <button type="submit">LOGIN</button>
            </form>
            <div class="hint">
                Default: admin / admin123
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        print("No session found, redirecting to login")
        return redirect('/login')
    
    print(f"Dashboard accessed by: {session.get('user')}")
    
    # Get statistics
    from reports import ReportGenerator
    report_gen = ReportGenerator()
    stats = report_gen.generate_summary_report()
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Dashboard - Library System</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 0;
                background: #f5f5f5;
            }}
            .header {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }}
            .container {{
                max-width: 1200px;
                margin: 30px auto;
                padding: 0 20px;
            }}
            .stats {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin-top: 30px;
            }}
            .stat-card {{
                background: white;
                padding: 25px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                text-align: center;
            }}
            .stat-value {{
                font-size: 36px;
                font-weight: bold;
                color: #667eea;
                margin: 10px 0;
            }}
            .stat-label {{
                color: #666;
                font-size: 14px;
            }}
            .nav {{
                display: flex;
                gap: 15px;
                margin-top: 20px;
            }}
            .nav a {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 12px 24px;
                border-radius: 5px;
                text-decoration: none;
                font-weight: bold;
            }}
            .nav a:hover {{
                opacity: 0.9;
            }}
            .logout {{
                background: white;
                color: #667eea;
                padding: 8px 16px;
                border: 2px solid white;
                border-radius: 5px;
                text-decoration: none;
                font-weight: bold;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>📚 Library Dashboard</h1>
            <div>
                <span>Welcome, {session.get('user')}!</span>
                <a href="/logout" class="logout">Logout</a>
            </div>
        </div>
        <div class="container">
            <h2>Library Statistics</h2>
            <div class="stats">
                <div class="stat-card">
                    <div class="stat-value">{stats.get('Total Books (Unique)', 0)}</div>
                    <div class="stat-label">Total Books</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">{stats.get('Available Books', 0)}</div>
                    <div class="stat-label">Available Books</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">{stats.get('Currently Issued', 0)}</div>
                    <div class="stat-label">Currently Issued</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">{stats.get('Overdue Books', 0)}</div>
                    <div class="stat-label">Overdue Books</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">{stats.get('Total Members', 0)}</div>
                    <div class="stat-label">Total Members</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">{stats.get('Active Members', 0)}</div>
                    <div class="stat-label">Active Members</div>
                </div>
            </div>
            <div class="nav">
                <a href="/books">📚 Manage Books</a>
                <a href="/members">👥 Manage Members</a>
                <a href="/transactions">🔄 Transactions</a>
                <a href="/reports">📊 Reports</a>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/books')
def books():
    if 'user' not in session:
        return redirect('/login')
    
    from book_manager import BookManager
    book_mgr = BookManager()
    all_books = book_mgr.get_all_books()
    
    books_html = ""
    for book in all_books:
        books_html += f'''
        <tr>
            <td>{book.book_id}</td>
            <td><strong>{book.title}</strong></td>
            <td>{book.author}</td>
            <td>{book.isbn}</td>
            <td><span class="badge">{book.category}</span></td>
            <td>{book.quantity}</td>
            <td>{book.available}</td>
        </tr>
        '''
    
    if not all_books:
        books_html = '<tr><td colspan="7" style="text-align:center; padding: 40px;">No books found. <a href="/add_book">Add your first book!</a></td></tr>'
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Books - Library System</title>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{ font-family: Arial; background: #f5f5f5; }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; display: flex; justify-content: space-between; align-items: center; }}
            .container {{ max-width: 1400px; margin: 30px auto; padding: 0 20px; }}
            .btn {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 12px 24px; border-radius: 5px; text-decoration: none; display: inline-block; margin: 5px; border: none; cursor: pointer; font-size: 14px; }}
            .btn:hover {{ opacity: 0.9; }}
            .btn-success {{ background: linear-gradient(135deg, #56ab2f 0%, #a8e063 100%); }}
            table {{ width: 100%; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            th {{ background: #667eea; color: white; padding: 15px; text-align: left; }}
            td {{ padding: 15px; border-bottom: 1px solid #eee; }}
            tr:hover {{ background: #f8f9fa; }}
            .badge {{ background: #667eea; color: white; padding: 5px 10px; border-radius: 3px; font-size: 12px; }}
            .actions {{ margin-bottom: 20px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1><i class="fas fa-book"></i> Books Management</h1>
            <a href="/dashboard" class="btn">← Back to Dashboard</a>
        </div>
        <div class="container">
            <div class="actions">
                <a href="/add_book" class="btn btn-success"><i class="fas fa-plus"></i> Add New Book</a>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Title</th>
                        <th>Author</th>
                        <th>ISBN</th>
                        <th>Category</th>
                        <th>Quantity</th>
                        <th>Available</th>
                    </tr>
                </thead>
                <tbody>
                    {books_html}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    '''

@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    if 'user' not in session:
        return redirect('/login')
    
    if request.method == 'POST':
        from book_manager import BookManager
        from models import Book
        
        book = Book(
            title=request.form.get('title'),
            author=request.form.get('author'),
            isbn=request.form.get('isbn'),
            category=request.form.get('category'),
            quantity=int(request.form.get('quantity', 1)),
            available=int(request.form.get('quantity', 1))
        )
        
        book_mgr = BookManager()
        success, message = book_mgr.add_book(book)
        
        if success:
            return '<html><body><h2>✅ Book Added Successfully!</h2><p><a href="/books">View Books</a> | <a href="/add_book">Add Another</a></p></body></html>'
        else:
            return f'<html><body><h2>❌ Error: {message}</h2><p><a href="/add_book">Try Again</a></p></body></html>'
    
    import config
    categories_options = ''.join([f'<option value="{cat}">{cat}</option>' for cat in config.BOOK_CATEGORIES])
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Add Book</title>
        <style>
            body {{ font-family: Arial; background: #f5f5f5; padding: 20px; }}
            .form-container {{ max-width: 600px; margin: 0 auto; background: white; padding: 40px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            h2 {{ color: #667eea; margin-bottom: 30px; }}
            .form-group {{ margin-bottom: 20px; }}
            label {{ display: block; margin-bottom: 5px; font-weight: bold; }}
            input, select {{ width: 100%; padding: 12px; border: 2px solid #ddd; border-radius: 5px; font-size: 14px; }}
            input:focus, select:focus {{ border-color: #667eea; outline: none; }}
            button {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 12px 24px; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; width: 100%; }}
            button:hover {{ opacity: 0.9; }}
            .back-link {{ text-align: center; margin-top: 20px; }}
        </style>
    </head>
    <body>
        <div class="form-container">
            <h2>📚 Add New Book</h2>
            <form method="POST">
                <div class="form-group">
                    <label>Book Title *</label>
                    <input type="text" name="title" required>
                </div>
                <div class="form-group">
                    <label>Author *</label>
                    <input type="text" name="author" required>
                </div>
                <div class="form-group">
                    <label>ISBN *</label>
                    <input type="text" name="isbn" required>
                </div>
                <div class="form-group">
                    <label>Category *</label>
                    <select name="category" required>
                        <option value="">Select Category</option>
                        {categories_options}
                    </select>
                </div>
                <div class="form-group">
                    <label>Quantity *</label>
                    <input type="number" name="quantity" value="1" min="1" required>
                </div>
                <button type="submit">Add Book</button>
            </form>
            <div class="back-link">
                <a href="/books">← Back to Books</a>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/members')
def members():
    if 'user' not in session:
        return redirect('/login')
    
    from member_manager import MemberManager
    member_mgr = MemberManager()
    all_members = member_mgr.get_all_members()
    
    members_html = ""
    for member in all_members:
        members_html += f'''
        <tr>
            <td>{member.member_id}</td>
            <td><strong>{member.name}</strong></td>
            <td>{member.email}</td>
            <td>{member.phone}</td>
            <td><span class="badge">{member.member_type}</span></td>
            <td><span class="badge-{member.status.lower()}">{member.status}</span></td>
        </tr>
        '''
    
    if not all_members:
        members_html = '<tr><td colspan="6" style="text-align:center; padding: 40px;">No members found. <a href="/add_member">Register your first member!</a></td></tr>'
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Members - Library System</title>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{ font-family: Arial; background: #f5f5f5; }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; display: flex; justify-content: space-between; align-items: center; }}
            .container {{ max-width: 1400px; margin: 30px auto; padding: 0 20px; }}
            .btn {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 12px 24px; border-radius: 5px; text-decoration: none; display: inline-block; margin: 5px; }}
            .btn:hover {{ opacity: 0.9; }}
            .btn-success {{ background: linear-gradient(135deg, #56ab2f 0%, #a8e063 100%); }}
            table {{ width: 100%; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            th {{ background: #667eea; color: white; padding: 15px; text-align: left; }}
            td {{ padding: 15px; border-bottom: 1px solid #eee; }}
            tr:hover {{ background: #f8f9fa; }}
            .badge {{ background: #667eea; color: white; padding: 5px 10px; border-radius: 3px; font-size: 12px; }}
            .badge-active {{ background: #28a745; color: white; padding: 5px 10px; border-radius: 3px; font-size: 12px; }}
            .badge-inactive {{ background: #6c757d; color: white; padding: 5px 10px; border-radius: 3px; font-size: 12px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1><i class="fas fa-users"></i> Members Management</h1>
            <a href="/dashboard" class="btn">← Back to Dashboard</a>
        </div>
        <div class="container">
            <div style="margin-bottom: 20px;">
                <a href="/add_member" class="btn btn-success"><i class="fas fa-user-plus"></i> Add New Member</a>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Type</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {members_html}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    '''

@app.route('/add_member', methods=['GET', 'POST'])
def add_member():
    if 'user' not in session:
        return redirect('/login')
    
    if request.method == 'POST':
        from member_manager import MemberManager
        from models import Member
        
        member = Member(
            name=request.form.get('name'),
            email=request.form.get('email'),
            phone=request.form.get('phone'),
            member_type=request.form.get('member_type')
        )
        
        member_mgr = MemberManager()
        success, message = member_mgr.add_member(member)
        
        if success:
            return '<html><body><h2>✅ Member Added Successfully!</h2><p><a href="/members">View Members</a> | <a href="/add_member">Add Another</a></p></body></html>'
        else:
            return f'<html><body><h2>❌ Error: {message}</h2><p><a href="/add_member">Try Again</a></p></body></html>'
    
    import config
    types_options = ''.join([f'<option value="{t}">{t}</option>' for t in config.MEMBER_TYPES])
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Add Member</title>
        <style>
            body {{ font-family: Arial; background: #f5f5f5; padding: 20px; }}
            .form-container {{ max-width: 600px; margin: 0 auto; background: white; padding: 40px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            h2 {{ color: #667eea; margin-bottom: 30px; }}
            .form-group {{ margin-bottom: 20px; }}
            label {{ display: block; margin-bottom: 5px; font-weight: bold; }}
            input, select {{ width: 100%; padding: 12px; border: 2px solid #ddd; border-radius: 5px; font-size: 14px; }}
            button {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 12px 24px; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; width: 100%; }}
        </style>
    </head>
    <body>
        <div class="form-container">
            <h2>👤 Register New Member</h2>
            <form method="POST">
                <div class="form-group">
                    <label>Full Name *</label>
                    <input type="text" name="name" required>
                </div>
                <div class="form-group">
                    <label>Email *</label>
                    <input type="email" name="email" required>
                </div>
                <div class="form-group">
                    <label>Phone *</label>
                    <input type="tel" name="phone" required>
                </div>
                <div class="form-group">
                    <label>Member Type *</label>
                    <select name="member_type" required>
                        <option value="">Select Type</option>
                        {types_options}
                    </select>
                </div>
                <button type="submit">Register Member</button>
            </form>
            <div style="text-align:center; margin-top: 20px;">
                <a href="/members">← Back to Members</a>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/transactions')
def transactions():
    if 'user' not in session:
        return redirect('/login')
    
    from transaction_manager import TransactionManager
    trans_mgr = TransactionManager()
    issued = trans_mgr.get_issued_transactions()
    
    trans_html = ""
    for trans in issued:
        trans_html += f'''
        <tr>
            <td>{trans[0]}</td>
            <td><strong>{trans[8]}</strong></td>
            <td>{trans[11]}</td>
            <td>{trans[3]}</td>
            <td>{trans[4]}</td>
            <td><a href="/return/{trans[0]}" style="background: #28a745; color: white; padding: 8px 16px; border-radius: 5px; text-decoration: none;">Return</a></td>
        </tr>
        '''
    
    if not issued:
        trans_html = '<tr><td colspan="6" style="text-align:center; padding: 40px;">No books currently issued. <a href="/issue_book">Issue a book!</a></td></tr>'
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Transactions</title>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{ font-family: Arial; background: #f5f5f5; }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; display: flex; justify-content: space-between; align-items: center; }}
            .container {{ max-width: 1400px; margin: 30px auto; padding: 0 20px; }}
            .btn {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 12px 24px; border-radius: 5px; text-decoration: none; display: inline-block; margin: 5px; }}
            table {{ width: 100%; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            th {{ background: #667eea; color: white; padding: 15px; text-align: left; }}
            td {{ padding: 15px; border-bottom: 1px solid #eee; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1><i class="fas fa-exchange-alt"></i> Transactions</h1>
            <a href="/dashboard" class="btn">← Dashboard</a>
        </div>
        <div class="container">
            <div style="margin-bottom: 20px;">
                <a href="/issue_book" class="btn"><i class="fas fa-arrow-right"></i> Issue Book</a>
            </div>
            <h3>Currently Issued Books</h3>
            <table>
                <thead>
                    <tr>
                        <th>Trans ID</th>
                        <th>Book</th>
                        <th>Member</th>
                        <th>Issue Date</th>
                        <th>Due Date</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {trans_html}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    '''

@app.route('/issue_book', methods=['GET', 'POST'])
def issue_book():
    if 'user' not in session:
        return redirect('/login')
    
    if request.method == 'POST':
        from transaction_manager import TransactionManager
        book_id = int(request.form.get('book_id'))
        member_id = int(request.form.get('member_id'))
        
        trans_mgr = TransactionManager()
        success, message = trans_mgr.issue_book(book_id, member_id)
        
        if success:
            return f'<html><body><h2>✅ {message}</h2><p><a href="/transactions">View Transactions</a></p></body></html>'
        else:
            return f'<html><body><h2>❌ {message}</h2><p><a href="/issue_book">Try Again</a></p></body></html>'
    
    from book_manager import BookManager
    from member_manager import MemberManager
    
    book_mgr = BookManager()
    member_mgr = MemberManager()
    
    books = book_mgr.get_available_books()
    members = member_mgr.get_active_members()
    
    books_options = ''.join([f'<option value="{b.book_id}">{b.title} by {b.author} (Available: {b.available})</option>' for b in books])
    members_options = ''.join([f'<option value="{m.member_id}">{m.name} - {m.email}</option>' for m in members])
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Issue Book</title>
        <style>
            body {{ font-family: Arial; background: #f5f5f5; padding: 20px; }}
            .form-container {{ max-width: 600px; margin: 0 auto; background: white; padding: 40px; border-radius: 10px; }}
            h2 {{ color: #667eea; }}
            .form-group {{ margin-bottom: 20px; }}
            label {{ display: block; margin-bottom: 5px; font-weight: bold; }}
            select {{ width: 100%; padding: 12px; border: 2px solid #ddd; border-radius: 5px; }}
            button {{ background: #667eea; color: white; padding: 12px 24px; border: none; border-radius: 5px; cursor: pointer; width: 100%; }}
        </style>
    </head>
    <body>
        <div class="form-container">
            <h2>📤 Issue Book</h2>
            <form method="POST">
                <div class="form-group">
                    <label>Select Book *</label>
                    <select name="book_id" required>
                        <option value="">Choose a book...</option>
                        {books_options}
                    </select>
                </div>
                <div class="form-group">
                    <label>Select Member *</label>
                    <select name="member_id" required>
                        <option value="">Choose a member...</option>
                        {members_options}
                    </select>
                </div>
                <button type="submit">Issue Book</button>
            </form>
            <div style="text-align:center; margin-top: 20px;">
                <a href="/transactions">← Back</a>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/return/<int:transaction_id>')
def return_book_action(transaction_id):
    if 'user' not in session:
        return redirect('/login')
    
    from transaction_manager import TransactionManager
    trans_mgr = TransactionManager()
    success, message, fine = trans_mgr.return_book(transaction_id)
    
    if success:
        return f'<html><body><h2>✅ {message}</h2><p><a href="/transactions">Back to Transactions</a></p></body></html>'
    else:
        return f'<html><body><h2>❌ {message}</h2><p><a href="/transactions">Back to Transactions</a></p></body></html>'

@app.route('/reports')
def reports():
    if 'user' not in session:
        return redirect('/login')
    
    from reports import ReportGenerator
    report_gen = ReportGenerator()
    
    summary = report_gen.generate_summary_report()
    popular = report_gen.get_most_issued_books(5)
    
    popular_html = ""
    for idx, book in enumerate(popular, 1):
        popular_html += f"<tr><td>{idx}</td><td>{book[0]}</td><td>{book[1]}</td><td>{book[2]}</td></tr>"
    
    if not popular:
        popular_html = "<tr><td colspan='4' style='text-align:center;'>No data yet</td></tr>"
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Reports</title>
        <style>
            body {{ font-family: Arial; background: #f5f5f5; }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; }}
            .container {{ max-width: 1200px; margin: 30px auto; padding: 0 20px; }}
            .stats-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin: 30px 0; }}
            .stat-card {{ background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); text-align: center; }}
            .stat-value {{ font-size: 32px; font-weight: bold; color: #667eea; }}
            table {{ width: 100%; background: white; border-radius: 10px; padding: 20px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            th {{ background: #667eea; color: white; padding: 12px; }}
            td {{ padding: 12px; border-bottom: 1px solid #eee; }}
            .btn {{ background: #667eea; color: white; padding: 10px 20px; border-radius: 5px; text-decoration: none; margin: 5px; display: inline-block; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>📊 Reports & Analytics</h1>
        </div>
        <div class="container">
            <div style="margin-bottom: 20px;">
                <a href="/dashboard" class="btn">← Dashboard</a>
            </div>
            
            <h2>Summary</h2>
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-value">{summary['Total Books (Unique)']}</div>
                    <div>Total Books</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">{summary['Available Books']}</div>
                    <div>Available</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">{summary['Currently Issued']}</div>
                    <div>Issued</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">{summary['Total Members']}</div>
                    <div>Members</div>
                </div>
            </div>
            
            <h2>Most Issued Books</h2>
            <table>
                <thead>
                    <tr><th>Rank</th><th>Title</th><th>Author</th><th>Times Issued</th></tr>
                </thead>
                <tbody>
                    {popular_html}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    '''

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

if __name__ == '__main__':
    print("\n" + "="*60)
    print("  LIBRARY AUTOMATION SYSTEM - SIMPLIFIED VERSION")
    print("="*60)
    print("\n✓ Database initialized")
    print("✓ Starting Flask server...")
    print("\n🌐 Open in browser: http://localhost:5000")
    print("\n🔐 Login:")
    print("   Username: admin")
    print("   Password: admin123")
    print("\n" + "="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
