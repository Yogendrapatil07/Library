"""
GUI Module using CustomTkinter - Part 1
Modern graphical user interface for Library Automation System
"""

import customtkinter as ctk
from tkinter import messagebox, ttk
from datetime import datetime
import config
from auth import Authentication
from book_manager import BookManager
from member_manager import MemberManager
from transaction_manager import TransactionManager
from reports import ReportGenerator
from models import Book, Member

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class LibraryGUI:
    """Main GUI class for Library Automation System"""
    
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title(config.APP_NAME)
        self.root.geometry("1200x700")
        
        # Initialize managers
        self.auth = Authentication()
        self.book_manager = BookManager()
        self.member_manager = MemberManager()
        self.transaction_manager = TransactionManager()
        self.report_generator = ReportGenerator()
        
        # Show login screen
        self.show_login_screen()
    
    def run(self):
        """Start the GUI application"""
        self.root.mainloop()
    
    def show_login_screen(self):
        """Display login screen"""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        login_frame = ctk.CTkFrame(self.root, width=400, height=400)
        login_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        ctk.CTkLabel(login_frame, text="Library Automation System",
                    font=("Arial", 24, "bold")).pack(pady=30)
        
        ctk.CTkLabel(login_frame, text="Username:").pack(pady=5)
        username_entry = ctk.CTkEntry(login_frame, width=250)
        username_entry.pack(pady=5)
        
        ctk.CTkLabel(login_frame, text="Password:").pack(pady=5)
        password_entry = ctk.CTkEntry(login_frame, width=250, show="*")
        password_entry.pack(pady=5)
        
        def login_action():
            success, message = self.auth.login(username_entry.get(), password_entry.get())
            if success:
                messagebox.showinfo("Success", message)
                self.show_main_dashboard()
            else:
                messagebox.showerror("Error", message)
        
        ctk.CTkButton(login_frame, text="Login", command=login_action,
                     width=250).pack(pady=20)
        password_entry.bind('<Return>', lambda e: login_action())
    
    def show_main_dashboard(self):
        """Display main dashboard after login"""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Sidebar
        sidebar = ctk.CTkFrame(self.root, width=200, corner_radius=0)
        sidebar.pack(side="left", fill="y")
        
        ctk.CTkLabel(sidebar, text="LAS", font=("Arial", 30, "bold")).pack(pady=20)
        ctk.CTkLabel(sidebar, text=f"User: {self.auth.get_current_user()}",
                    font=("Arial", 12)).pack(pady=10)
        
        nav_buttons = [
            ("Dashboard", self.show_dashboard_tab),
            ("Books", self.show_books_tab),
            ("Members", self.show_members_tab),
            ("Issue/Return", self.show_transactions_tab),
            ("Reports", self.show_reports_tab),
        ]
        
        for btn_text, btn_command in nav_buttons:
            ctk.CTkButton(sidebar, text=btn_text, command=btn_command,
                         width=180, height=40).pack(pady=10, padx=10)
        
        ctk.CTkButton(sidebar, text="Logout", command=self.logout, width=180,
                     fg_color="red", hover_color="darkred").pack(side="bottom", pady=20, padx=10)
        
        self.main_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.main_frame.pack(side="right", fill="both", expand=True)
        
        self.show_dashboard_tab()
    
    def clear_main_frame(self):
        """Clear the main content frame"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    def logout(self):
        """Logout and return to login screen"""
        self.auth.logout()
        self.show_login_screen()
    
    def show_dashboard_tab(self):
        """Show dashboard with statistics"""
        self.clear_main_frame()
        
        ctk.CTkLabel(self.main_frame, text="Dashboard",
                    font=("Arial", 28, "bold")).pack(pady=20)
        
        report = self.report_generator.generate_summary_report()
        
        stats_frame = ctk.CTkFrame(self.main_frame)
        stats_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        row, col = 0, 0
        for key, value in report.items():
            if key != 'Generated On':
                card = ctk.CTkFrame(stats_frame, width=250, height=120)
                card.grid(row=row, column=col, padx=20, pady=20, sticky="nsew")
                
                ctk.CTkLabel(card, text=str(value),
                           font=("Arial", 32, "bold")).pack(pady=15)
                ctk.CTkLabel(card, text=key, font=("Arial", 14)).pack()
                
                col += 1
                if col > 2:
                    col, row = 0, row + 1
        
        for i in range(3):
            stats_frame.grid_columnconfigure(i, weight=1)
    
    def show_books_tab(self):
        """Show books management tab"""
        self.clear_main_frame()
        
        ctk.CTkLabel(self.main_frame, text="Book Management",
                    font=("Arial", 28, "bold")).pack(pady=20)
        
        action_frame = ctk.CTkFrame(self.main_frame)
        action_frame.pack(pady=10, padx=20, fill="x")
        
        search_entry = ctk.CTkEntry(action_frame, placeholder_text="Search books...", width=300)
        search_entry.pack(side="left", padx=5)
        
        ctk.CTkButton(action_frame, text="Search",
                     command=lambda: self.refresh_books_table(
                         self.book_manager.search_books(search_entry.get())),
                     width=100).pack(side="left", padx=5)
        
        ctk.CTkButton(action_frame, text="+ Add Book",
                     command=self.show_add_book_dialog,
                     width=120).pack(side="right", padx=5)
        
        # Books table
        table_frame = ctk.CTkFrame(self.main_frame)
        table_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        columns = ("ID", "Title", "Author", "ISBN", "Category", "Quantity", "Available")
        self.books_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.books_tree.heading(col, text=col)
            self.books_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.books_tree.yview)
        self.books_tree.configure(yscrollcommand=scrollbar.set)
        self.books_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Action buttons
        btn_frame = ctk.CTkFrame(self.main_frame)
        btn_frame.pack(pady=10, padx=20)
        
        ctk.CTkButton(btn_frame, text="Edit", command=self.edit_book, width=100).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Delete", command=self.delete_book,
                     width=100, fg_color="red", hover_color="darkred").pack(side="left", padx=5)
        
        self.refresh_books_table()
    
    def refresh_books_table(self, books=None):
        """Refresh the books table"""
        if not hasattr(self, 'books_tree'):
            return
        
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)
        
        if books is None:
            books = self.book_manager.get_all_books()
        
        for book in books:
            self.books_tree.insert("", "end", values=(
                book.book_id, book.title, book.author, book.isbn,
                book.category, book.quantity, book.available
            ))
    
    def show_add_book_dialog(self):
        """Show dialog to add a new book"""
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("Add New Book")
        dialog.geometry("400x500")
        dialog.grab_set()
        
        ctk.CTkLabel(dialog, text="Add New Book", font=("Arial", 20, "bold")).pack(pady=20)
        
        fields = {}
        for label, key in [("Title:", "title"), ("Author:", "author"), ("ISBN:", "isbn")]:
            ctk.CTkLabel(dialog, text=label).pack(pady=5)
            fields[key] = ctk.CTkEntry(dialog, width=300)
            fields[key].pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Category:").pack(pady=5)
        fields['category'] = ctk.CTkComboBox(dialog, values=config.BOOK_CATEGORIES, width=300)
        fields['category'].pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Quantity:").pack(pady=5)
        fields['quantity'] = ctk.CTkEntry(dialog, width=300)
        fields['quantity'].insert(0, "1")
        fields['quantity'].pack(pady=5)
        
        def save_book():
            book = Book(
                title=fields['title'].get(),
                author=fields['author'].get(),
                isbn=fields['isbn'].get(),
                category=fields['category'].get(),
                quantity=int(fields['quantity'].get() or 1),
                available=int(fields['quantity'].get() or 1)
            )
            
            success, message = self.book_manager.add_book(book)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_books_table()
                dialog.destroy()
            else:
                messagebox.showerror("Error", message)
        
        ctk.CTkButton(dialog, text="Save", command=save_book, width=200).pack(pady=20)
    
    def edit_book(self):
        """Edit selected book"""
        selected = self.books_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a book to edit")
            return
        
        book_id = self.books_tree.item(selected[0])['values'][0]
        book = self.book_manager.get_book_by_id(book_id)
        
        if not book:
            return
        
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("Edit Book")
        dialog.geometry("400x550")
        dialog.grab_set()
        
        ctk.CTkLabel(dialog, text="Edit Book", font=("Arial", 20, "bold")).pack(pady=20)
        
        fields = {}
        for label, key, value in [("Title:", "title", book.title),
                                   ("Author:", "author", book.author),
                                   ("ISBN:", "isbn", book.isbn)]:
            ctk.CTkLabel(dialog, text=label).pack(pady=5)
            fields[key] = ctk.CTkEntry(dialog, width=300)
            fields[key].insert(0, value)
            fields[key].pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Category:").pack(pady=5)
        fields['category'] = ctk.CTkComboBox(dialog, values=config.BOOK_CATEGORIES, width=300)
        fields['category'].set(book.category)
        fields['category'].pack(pady=5)
        
        for label, key, value in [("Quantity:", "quantity", book.quantity),
                                  ("Available:", "available", book.available)]:
            ctk.CTkLabel(dialog, text=label).pack(pady=5)
            fields[key] = ctk.CTkEntry(dialog, width=300)
            fields[key].insert(0, str(value))
            fields[key].pack(pady=5)
        
        def update_book():
            book.title = fields['title'].get()
            book.author = fields['author'].get()
            book.isbn = fields['isbn'].get()
            book.category = fields['category'].get()
            book.quantity = int(fields['quantity'].get())
            book.available = int(fields['available'].get())
            
            success, message = self.book_manager.update_book(book)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_books_table()
                dialog.destroy()
            else:
                messagebox.showerror("Error", message)
        
        ctk.CTkButton(dialog, text="Update", command=update_book, width=200).pack(pady=20)
    
    def delete_book(self):
        """Delete selected book"""
        selected = self.books_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a book to delete")
            return
        
        item = self.books_tree.item(selected[0])
        book_id, book_title = item['values'][0], item['values'][1]
        
        if messagebox.askyesno("Confirm Delete", f"Delete '{book_title}'?"):
            success, message = self.book_manager.delete_book(book_id)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_books_table()
            else:
                messagebox.showerror("Error", message)
    
    def show_members_tab(self):
        """Show members management - similar structure to books"""
        self.clear_main_frame()
        
        ctk.CTkLabel(self.main_frame, text="Member Management",
                    font=("Arial", 28, "bold")).pack(pady=20)
        
        action_frame = ctk.CTkFrame(self.main_frame)
        action_frame.pack(pady=10, padx=20, fill="x")
        
        search_entry = ctk.CTkEntry(action_frame, placeholder_text="Search members...", width=300)
        search_entry.pack(side="left", padx=5)
        
        ctk.CTkButton(action_frame, text="Search",
                     command=lambda: self.refresh_members_table(
                         self.member_manager.search_members(search_entry.get())),
                     width=100).pack(side="left", padx=5)
        
        ctk.CTkButton(action_frame, text="+ Add Member",
                     command=self.show_add_member_dialog,
                     width=140).pack(side="right", padx=5)
        
        table_frame = ctk.CTkFrame(self.main_frame)
        table_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        columns = ("ID", "Name", "Email", "Phone", "Type", "Status")
        self.members_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.members_tree.heading(col, text=col)
            self.members_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.members_tree.yview)
        self.members_tree.configure(yscrollcommand=scrollbar.set)
        self.members_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        btn_frame = ctk.CTkFrame(self.main_frame)
        btn_frame.pack(pady=10, padx=20)
        
        ctk.CTkButton(btn_frame, text="Edit", command=self.edit_member, width=100).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Delete", command=self.delete_member,
                     width=100, fg_color="red", hover_color="darkred").pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="View History",
                     command=self.view_member_history, width=120).pack(side="left", padx=5)
        
        self.refresh_members_table()
    
    def refresh_members_table(self, members=None):
        """Refresh the members table"""
        if not hasattr(self, 'members_tree'):
            return
        
        for item in self.members_tree.get_children():
            self.members_tree.delete(item)
        
        if members is None:
            members = self.member_manager.get_all_members()
        
        for member in members:
            self.members_tree.insert("", "end", values=(
                member.member_id, member.name, member.email,
                member.phone, member.member_type, member.status
            ))
    
    def show_add_member_dialog(self):
        """Show dialog to add new member"""
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("Add New Member")
        dialog.geometry("400x450")
        dialog.grab_set()
        
        ctk.CTkLabel(dialog, text="Add New Member", font=("Arial", 20, "bold")).pack(pady=20)
        
        fields = {}
        for label, key in [("Name:", "name"), ("Email:", "email"), ("Phone:", "phone")]:
            ctk.CTkLabel(dialog, text=label).pack(pady=5)
            fields[key] = ctk.CTkEntry(dialog, width=300)
            fields[key].pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Member Type:").pack(pady=5)
        fields['member_type'] = ctk.CTkComboBox(dialog, values=config.MEMBER_TYPES, width=300)
        fields['member_type'].pack(pady=5)
        
        def save_member():
            member = Member(
                name=fields['name'].get(),
                email=fields['email'].get(),
                phone=fields['phone'].get(),
                member_type=fields['member_type'].get()
            )
            
            success, message = self.member_manager.add_member(member)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_members_table()
                dialog.destroy()
            else:
                messagebox.showerror("Error", message)
        
        ctk.CTkButton(dialog, text="Save", command=save_member, width=200).pack(pady=20)
    
    def edit_member(self):
        """Edit selected member"""
        selected = self.members_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a member to edit")
            return
        
        member_id = self.members_tree.item(selected[0])['values'][0]
        member = self.member_manager.get_member_by_id(member_id)
        
        if not member:
            return
        
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("Edit Member")
        dialog.geometry("400x520")
        dialog.grab_set()
        
        ctk.CTkLabel(dialog, text="Edit Member", font=("Arial", 20, "bold")).pack(pady=20)
        
        fields = {}
        for label, key, value in [("Name:", "name", member.name),
                                   ("Email:", "email", member.email),
                                   ("Phone:", "phone", member.phone)]:
            ctk.CTkLabel(dialog, text=label).pack(pady=5)
            fields[key] = ctk.CTkEntry(dialog, width=300)
            fields[key].insert(0, value)
            fields[key].pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Member Type:").pack(pady=5)
        fields['member_type'] = ctk.CTkComboBox(dialog, values=config.MEMBER_TYPES, width=300)
        fields['member_type'].set(member.member_type)
        fields['member_type'].pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Status:").pack(pady=5)
        fields['status'] = ctk.CTkComboBox(dialog, values=["Active", "Inactive"], width=300)
        fields['status'].set(member.status)
        fields['status'].pack(pady=5)
        
        def update_member():
            member.name = fields['name'].get()
            member.email = fields['email'].get()
            member.phone = fields['phone'].get()
            member.member_type = fields['member_type'].get()
            member.status = fields['status'].get()
            
            success, message = self.member_manager.update_member(member)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_members_table()
                dialog.destroy()
            else:
                messagebox.showerror("Error", message)
        
        ctk.CTkButton(dialog, text="Update", command=update_member, width=200).pack(pady=20)
    
    def delete_member(self):
        """Delete selected member"""
        selected = self.members_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a member to delete")
            return
        
        item = self.members_tree.item(selected[0])
        member_id, member_name = item['values'][0], item['values'][1]
        
        if messagebox.askyesno("Confirm Delete", f"Delete member '{member_name}'?"):
            success, message = self.member_manager.delete_member(member_id)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_members_table()
            else:
                messagebox.showerror("Error", message)
    
    def view_member_history(self):
        """View borrowing history of selected member"""
        selected = self.members_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a member")
            return
        
        item = self.members_tree.item(selected[0])
        member_id, member_name = item['values'][0], item['values'][1]
        
        history = self.member_manager.get_member_borrowing_history(member_id)
        
        dialog = ctk.CTkToplevel(self.root)
        dialog.title(f"Borrowing History - {member_name}")
        dialog.geometry("900x500")
        dialog.grab_set()
        
        ctk.CTkLabel(dialog, text=f"Borrowing History - {member_name}",
                    font=("Arial", 20, "bold")).pack(pady=20)
        
        table_frame = ctk.CTkFrame(dialog)
        table_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        columns = ("ID", "Book", "Issue Date", "Due Date", "Return Date", "Fine", "Status")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        for record in history:
            tree.insert("", "end", values=(
                record[0], record[8], record[3], record[4],
                record[5] or "Not Returned",
                f"₹{record[6]}" if record[6] > 0 else "₹0",
                record[7]
            ))
    
    def show_transactions_tab(self):
        """Show issue/return transactions tab"""
        from gui_transactions import TransactionsTab
        TransactionsTab(self).show()
    
    def show_reports_tab(self):
        """Show reports tab"""
        from gui_reports import ReportsTab
        ReportsTab(self).show()
