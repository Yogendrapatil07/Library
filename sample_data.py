"""
Sample Data Generator
Run this script to populate the database with sample data for testing
"""

from book_manager import BookManager
from member_manager import MemberManager
from transaction_manager import TransactionManager
from models import Book, Member

def add_sample_books():
    """Add sample books to the library"""
    book_manager = BookManager()
    
    sample_books = [
        Book(title="To Kill a Mockingbird", author="Harper Lee", 
             isbn="978-0-06-112008-4", category="Fiction", quantity=5, available=5),
        Book(title="1984", author="George Orwell", 
             isbn="978-0-452-28423-4", category="Fiction", quantity=4, available=4),
        Book(title="The Great Gatsby", author="F. Scott Fitzgerald", 
             isbn="978-0-7432-7356-5", category="Fiction", quantity=3, available=3),
        Book(title="Pride and Prejudice", author="Jane Austen", 
             isbn="978-0-14-143951-8", category="Fiction", quantity=3, available=3),
        Book(title="A Brief History of Time", author="Stephen Hawking", 
             isbn="978-0-553-38016-3", category="Science", quantity=4, available=4),
        Book(title="The Selfish Gene", author="Richard Dawkins", 
             isbn="978-0-19-929114-4", category="Science", quantity=2, available=2),
        Book(title="Clean Code", author="Robert C. Martin", 
             isbn="978-0-13-235088-4", category="Technology", quantity=5, available=5),
        Book(title="The Pragmatic Programmer", author="Andrew Hunt", 
             isbn="978-0-13-595705-9", category="Technology", quantity=3, available=3),
        Book(title="Sapiens", author="Yuval Noah Harari", 
             isbn="978-0-06-231609-7", category="History", quantity=4, available=4),
        Book(title="The Wright Brothers", author="David McCullough", 
             isbn="978-1-4767-2874-2", category="Biography", quantity=2, available=2),
        Book(title="Harry Potter and the Philosopher's Stone", author="J.K. Rowling", 
             isbn="978-0-7475-3269-9", category="Children", quantity=6, available=6),
        Book(title="The Hobbit", author="J.R.R. Tolkien", 
             isbn="978-0-547-92822-7", category="Fiction", quantity=4, available=4),
        Book(title="Introduction to Algorithms", author="Thomas H. Cormen", 
             isbn="978-0-262-03384-8", category="Technology", quantity=3, available=3),
        Book(title="The Art of War", author="Sun Tzu", 
             isbn="978-1-59030-943-7", category="History", quantity=2, available=2),
        Book(title="Steve Jobs", author="Walter Isaacson", 
             isbn="978-1-4516-4853-9", category="Biography", quantity=3, available=3),
    ]
    
    added = 0
    for book in sample_books:
        success, message = book_manager.add_book(book)
        if success:
            added += 1
            print(f"✓ Added: {book.title}")
        else:
            print(f"✗ Skipped: {book.title} ({message})")
    
    return added

def add_sample_members():
    """Add sample members to the library"""
    member_manager = MemberManager()
    
    sample_members = [
        Member(name="Alice Johnson", email="alice.johnson@example.com", 
               phone="555-0101", member_type="Student"),
        Member(name="Bob Smith", email="bob.smith@example.com", 
               phone="555-0102", member_type="Faculty"),
        Member(name="Carol Williams", email="carol.williams@example.com", 
               phone="555-0103", member_type="Staff"),
        Member(name="David Brown", email="david.brown@example.com", 
               phone="555-0104", member_type="Student"),
        Member(name="Emma Davis", email="emma.davis@example.com", 
               phone="555-0105", member_type="Student"),
        Member(name="Frank Miller", email="frank.miller@example.com", 
               phone="555-0106", member_type="Faculty"),
        Member(name="Grace Wilson", email="grace.wilson@example.com", 
               phone="555-0107", member_type="Public"),
        Member(name="Henry Moore", email="henry.moore@example.com", 
               phone="555-0108", member_type="Student"),
        Member(name="Ivy Taylor", email="ivy.taylor@example.com", 
               phone="555-0109", member_type="Staff"),
        Member(name="Jack Anderson", email="jack.anderson@example.com", 
               phone="555-0110", member_type="Public"),
    ]
    
    added = 0
    for member in sample_members:
        success, message = member_manager.add_member(member)
        if success:
            added += 1
            print(f"✓ Added: {member.name}")
        else:
            print(f"✗ Skipped: {member.name} ({message})")
    
    return added

def issue_sample_books():
    """Issue some books to demonstrate the system"""
    transaction_manager = TransactionManager()
    
    # Issue a few books (book_id, member_id pairs)
    sample_issues = [
        (1, 1),  # To Kill a Mockingbird to Alice Johnson
        (2, 2),  # 1984 to Bob Smith
        (5, 1),  # A Brief History of Time to Alice Johnson
        (7, 4),  # Clean Code to David Brown
        (11, 5), # Harry Potter to Emma Davis
    ]
    
    issued = 0
    for book_id, member_id in sample_issues:
        success, message = transaction_manager.issue_book(book_id, member_id)
        if success:
            issued += 1
            print(f"✓ Issued book {book_id} to member {member_id}")
        else:
            print(f"✗ Failed to issue book {book_id} to member {member_id}: {message}")
    
    return issued

def main():
    """Main function to populate sample data"""
    print("=" * 60)
    print("  LIBRARY AUTOMATION SYSTEM - SAMPLE DATA GENERATOR")
    print("=" * 60)
    print()
    print("This script will add sample data to your library database.")
    print("Existing data will not be affected (duplicates will be skipped).")
    print()
    
    response = input("Do you want to continue? (yes/no): ").strip().lower()
    
    if response not in ['yes', 'y']:
        print("Operation cancelled.")
        return
    
    print("\n" + "=" * 60)
    print("Adding Sample Books...")
    print("=" * 60)
    books_added = add_sample_books()
    print(f"\n✓ Added {books_added} books to the library\n")
    
    print("=" * 60)
    print("Adding Sample Members...")
    print("=" * 60)
    members_added = add_sample_members()
    print(f"\n✓ Added {members_added} members to the library\n")
    
    print("=" * 60)
    print("Issuing Sample Books...")
    print("=" * 60)
    books_issued = issue_sample_books()
    print(f"\n✓ Issued {books_issued} books\n")
    
    print("=" * 60)
    print("✅ SAMPLE DATA GENERATION COMPLETE!")
    print("=" * 60)
    print()
    print(f"Summary:")
    print(f"  • {books_added} books added")
    print(f"  • {members_added} members registered")
    print(f"  • {books_issued} books issued")
    print()
    print("You can now run 'python main.py' to see the data in action!")
    print()

if __name__ == "__main__":
    # Initialize database first
    from db import initialize_database
    
    if not initialize_database():
        print("Error: Could not initialize database!")
        input("Press Enter to exit...")
    else:
        main()
        input("\nPress Enter to exit...")
