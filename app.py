"""
Library Automation System - Flask Web Application
Main Flask application with all routes
"""

from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from functools import wraps
import config
from auth import Authentication
from book_manager import BookManager
from member_manager import MemberManager
from transaction_manager import TransactionManager
from reports import ReportGenerator
from models import Book, Member
from db import initialize_database
import secrets

app = Flask(__name__)
app.secret_key = 'library_automation_secret_key_change_in_production'

# Simple in-memory session store for development (works better with embedded browsers)
active_sessions = {}

def create_session(username, role):
    """Create a new session and return session token"""
    token = secrets.token_urlsafe(32)
    active_sessions[token] = {'user': username, 'role': role}
    return token

def get_session(token):
    """Get session data from token"""
    return active_sessions.get(token)

def clear_session(token):
    """Clear a session"""
    if token in active_sessions:
        del active_sessions[token]

# Initialize database on startup
initialize_database()

# Initialize managers
auth = Authentication()
book_manager = BookManager()
member_manager = MemberManager()
transaction_manager = TransactionManager()
report_generator = ReportGenerator()

# Template context processor to add session_token to all templates
@app.context_processor
def inject_session_token():
    token = request.args.get('session_token') or request.cookies.get('session_token')
    return dict(session_token=token if token else '')

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        print(f"=== LOGIN_REQUIRED CHECK ===")
        # Check for session token in URL parameter or cookie
        token = request.args.get('session_token') or request.cookies.get('session_token')
        print(f"Token from request: {token}")
        
        if token:
            session_data = get_session(token)
            print(f"Session data for token: {session_data}")
            if session_data:
                print(f"Access granted for user: {session_data.get('user')}")
                # Store in request context for use in view and templates
                request.session_data = session_data
                request.session_token = token
                # Also update Flask session for template compatibility
                session['user'] = session_data.get('user')
                session['role'] = session_data.get('role')
                session['_token'] = token
                return f(*args, **kwargs)
        
        print("Access denied - redirecting to login")
        flash('Please login to access this page', 'warning')
        return redirect(url_for('login'))
    return decorated_function

# Routes
@app.route('/')
def index():
    """Home page - redirect to dashboard if logged in, else login"""
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    print(f"=== LOGIN ROUTE CALLED === Method: {request.method}")
    
    # Clear any existing session data
    session.clear()
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        print(f"Login attempt - Username: '{username}', Password: '{password}'")
        print(f"Form data: {request.form}")
        
        # Direct database check for web version
        from db import Database
        db = Database()
        db.connect()
        user = db.fetch_one("SELECT * FROM users WHERE username = ? AND password = ?", 
                           (username, password))
        db.disconnect()
        
        print(f"User found: {user}")
        
        if user:
            # Create session token
            token = create_session(user[1], user[3])
            print(f"Session token created: {token}")
            flash(f'Welcome, {user[1]}!', 'success')
            print("=== REDIRECTING TO DASHBOARD ===")
            # Redirect with session token in URL
            response = redirect(url_for('dashboard', session_token=token))
            # Also try to set cookie as backup
            response.set_cookie('session_token', token, max_age=3600, samesite='None', secure=False)
            return response
        else:
            print("Login failed - Invalid credentials")
            flash('Invalid username or password!', 'danger')
    
    print("=== RENDERING LOGIN PAGE ===")
    return render_template('login.html')

@app.route('/favicon.ico')
def favicon():
    """Favicon route to prevent 404 errors"""
    return '', 204

@app.route('/test')
def test():
    """Test route to verify app is working"""
    return '<h1>Flask is Working!</h1><p>Go to <a href="/login">/login</a></p>'

@app.route('/debug')
def debug():
    """Debug session info"""
    return f'''
    <h1>Debug Info</h1>
    <p><strong>Session Data:</strong> {dict(session)}</p>
    <p><strong>User in session:</strong> {'user' in session}</p>
    <p><strong>User value:</strong> {session.get('user', 'NOT SET')}</p>
    <p><strong>Role:</strong> {session.get('role', 'NOT SET')}</p>
    <p><a href="/login">Login</a> | <a href="/dashboard">Dashboard</a></p>
    '''

@app.route('/logout')
def logout():
    """Logout user"""
    token = request.args.get('session_token') or request.cookies.get('session_token')
    if token:
        clear_session(token)
    session.clear()  # Clear Flask session
    auth.logout()
    flash('Logged out successfully', 'info')
    response = redirect(url_for('login'))
    response.set_cookie('session_token', '', expires=0)
    return response

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard with statistics"""
    try:
        print(f"=== DASHBOARD ACCESS ===")
        session_data = request.session_data
        token = request.session_token
        print(f"User in session: {session_data.get('user')}")
        report = report_generator.generate_summary_report()
        print(f"Dashboard loaded - Report: {report}")
        return render_template('dashboard.html', report=report, session_token=token, current_user=session_data.get('user'))
    except Exception as e:
        print(f"Dashboard error: {e}")
        flash(f'Error loading dashboard: {str(e)}', 'danger')
        return render_template('dashboard.html', report={}, session_token=request.session_token)

# Book Routes
@app.route('/books')
@login_required
def books():
    """Books listing page"""
    search = request.args.get('search', '')
    category = request.args.get('category', '')
    token = request.session_token
    
    if search:
        books_list = book_manager.search_books(search, category if category else None)
    elif category:
        books_list = book_manager.get_books_by_category(category)
    else:
        books_list = book_manager.get_all_books()
    
    return render_template('books.html', books=books_list, categories=config.BOOK_CATEGORIES, session_token=token)

@app.route('/books/add', methods=['GET', 'POST'])
@login_required
def add_book():
    """Add new book"""
    token = request.session_token
    if request.method == 'POST':
        book = Book(
            title=request.form.get('title'),
            author=request.form.get('author'),
            isbn=request.form.get('isbn'),
            category=request.form.get('category'),
            quantity=int(request.form.get('quantity', 1)),
            available=int(request.form.get('quantity', 1))
        )
        
        success, message = book_manager.add_book(book)
        flash(message, 'success' if success else 'danger')
        
        if success:
            return redirect(url_for('books', session_token=token))
    
    return render_template('book_form.html', book=None, categories=config.BOOK_CATEGORIES, session_token=token)

@app.route('/books/edit/<int:book_id>', methods=['GET', 'POST'])
@login_required
def edit_book(book_id):
    """Edit existing book"""
    token = request.session_token
    book = book_manager.get_book_by_id(book_id)
    
    if not book:
        flash('Book not found', 'danger')
        return redirect(url_for('books', session_token=token))
    
    if request.method == 'POST':
        book.title = request.form.get('title')
        book.author = request.form.get('author')
        book.isbn = request.form.get('isbn')
        book.category = request.form.get('category')
        book.quantity = int(request.form.get('quantity'))
        book.available = int(request.form.get('available'))
        
        success, message = book_manager.update_book(book)
        flash(message, 'success' if success else 'danger')
        
        if success:
            return redirect(url_for('books', session_token=token))
    
    return render_template('book_form.html', book=book, categories=config.BOOK_CATEGORIES, session_token=token)

@app.route('/books/delete/<int:book_id>')
@login_required
def delete_book(book_id):
    """Delete book"""
    token = request.session_token
    success, message = book_manager.delete_book(book_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('books', session_token=token))

# Member Routes
@app.route('/members')
@login_required
def members():
    """Members listing page"""
    token = request.session_token
    search = request.args.get('search', '')
    
    if search:
        members_list = member_manager.search_members(search)
    else:
        members_list = member_manager.get_all_members()
    
    return render_template('members.html', members=members_list, session_token=token)

@app.route('/members/add', methods=['GET', 'POST'])
@login_required
def add_member():
    """Add new member"""
    token = request.session_token
    if request.method == 'POST':
        member = Member(
            name=request.form.get('name'),
            email=request.form.get('email'),
            phone=request.form.get('phone'),
            member_type=request.form.get('member_type')
        )
        
        success, message = member_manager.add_member(member)
        flash(message, 'success' if success else 'danger')
        
        if success:
            return redirect(url_for('members', session_token=token))
    
    return render_template('member_form.html', member=None, member_types=config.MEMBER_TYPES, session_token=token)

@app.route('/members/edit/<int:member_id>', methods=['GET', 'POST'])
@login_required
def edit_member(member_id):
    """Edit existing member"""
    token = request.session_token
    member = member_manager.get_member_by_id(member_id)
    
    if not member:
        flash('Member not found', 'danger')
        return redirect(url_for('members', session_token=token))
    
    if request.method == 'POST':
        member.name = request.form.get('name')
        member.email = request.form.get('email')
        member.phone = request.form.get('phone')
        member.member_type = request.form.get('member_type')
        member.status = request.form.get('status')
        
        success, message = member_manager.update_member(member)
        flash(message, 'success' if success else 'danger')
        
        if success:
            return redirect(url_for('members', session_token=token))
    
    return render_template('member_form.html', member=member, member_types=config.MEMBER_TYPES, session_token=token)

@app.route('/members/delete/<int:member_id>')
@login_required
def delete_member(member_id):
    """Delete member"""
    token = request.session_token
    success, message = member_manager.delete_member(member_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('members', session_token=token))

@app.route('/members/history/<int:member_id>')
@login_required
def member_history(member_id):
    """View member borrowing history"""
    token = request.session_token
    member = member_manager.get_member_by_id(member_id)
    
    if not member:
        flash('Member not found', 'danger')
        return redirect(url_for('members', session_token=token))
    
    history = member_manager.get_member_borrowing_history(member_id)
    return render_template('member_history.html', member=member, history=history, session_token=token)

# Transaction Routes
@app.route('/transactions')
@login_required
def transactions():
    """Transactions page"""
    token = request.session_token
    return render_template('transactions.html', session_token=token)

@app.route('/transactions/issue', methods=['GET', 'POST'])
@login_required
def issue_book():
    """Issue book to member"""
    token = request.session_token
    if request.method == 'POST':
        book_id = int(request.form.get('book_id'))
        member_id = int(request.form.get('member_id'))
        
        success, message = transaction_manager.issue_book(book_id, member_id)
        flash(message, 'success' if success else 'danger')
        
        if success:
            return redirect(url_for('issued_books', session_token=token))
    
    available_books = book_manager.get_available_books()
    active_members = member_manager.get_active_members()
    
    return render_template('issue_book.html', books=available_books, members=active_members, session_token=token)

@app.route('/transactions/issued')
@login_required
def issued_books():
    """View all issued books"""
    token = request.session_token
    issued = transaction_manager.get_issued_transactions()
    return render_template('issued_books.html', transactions=issued, session_token=token)

@app.route('/transactions/overdue')
@login_required
def overdue_books():
    """View overdue books"""
    token = request.session_token
    from datetime import datetime
    overdue = transaction_manager.get_overdue_transactions()
    current_date = datetime.now()
    
    # Calculate days overdue for each
    overdue_with_days = []
    for trans in overdue:
        due_date = datetime.strptime(trans[4], config.DATE_FORMAT)
        days = (current_date - due_date).days
        overdue_with_days.append(trans + (days,))
    
    return render_template('overdue_books.html', transactions=overdue_with_days, session_token=token)

@app.route('/transactions/return/<int:transaction_id>')
@login_required
def return_book(transaction_id):
    """Return book"""
    token = request.session_token
    success, message, fine = transaction_manager.return_book(transaction_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('issued_books', session_token=token))

# Reports Routes
@app.route('/reports')
@login_required
def reports():
    """Reports page"""
    token = request.session_token
    summary = report_generator.generate_summary_report()
    category_data = report_generator.get_category_wise_books()
    popular_books = report_generator.get_most_issued_books(10)
    member_stats = report_generator.get_member_type_statistics()
    
    return render_template('reports.html', 
                         summary=summary,
                         category_data=category_data,
                         popular_books=popular_books,
                         member_stats=member_stats,
                         session_token=token)

@app.route('/reports/export/<data_type>')
@login_required
def export_report(data_type):
    """Export data to CSV"""
    token = request.session_token
    if data_type == 'books':
        success, message = report_generator.export_books_to_csv('books_export.csv')
    elif data_type == 'members':
        success, message = report_generator.export_members_to_csv('members_export.csv')
    elif data_type == 'transactions':
        success, message = report_generator.export_transactions_to_csv('transactions_export.csv')
    else:
        flash('Invalid export type', 'danger')
        return redirect(url_for('reports', session_token=token))
    
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('reports', session_token=token))

# API Routes for AJAX
@app.route('/api/books/search')
@login_required
def api_search_books():
    """API endpoint for book search"""
    query = request.args.get('q', '')
    books = book_manager.search_books(query)
    return jsonify([{
        'id': b.book_id,
        'title': b.title,
        'author': b.author,
        'available': b.available
    } for b in books])

@app.route('/api/members/search')
@login_required
def api_search_members():
    """API endpoint for member search"""
    query = request.args.get('q', '')
    members = member_manager.search_members(query)
    return jsonify([{
        'id': m.member_id,
        'name': m.name,
        'email': m.email,
        'type': m.member_type
    } for m in members])

if __name__ == '__main__':
    print("=" * 60)
    print("  Library Automation System - Web Application")
    print("=" * 60)
    print("\n✓ Database initialized")
    print("✓ Starting Flask server...")
    print("\n🌐 Access the application at: http://localhost:5000")
    print("\n🔐 Default Login:")
    print("   Username: admin")
    print("   Password: admin123")
    print("\n" + "=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
