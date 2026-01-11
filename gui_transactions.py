"""
GUI Transactions Module
Handles book issue and return interface
"""

import customtkinter as ctk
from tkinter import messagebox, ttk
from datetime import datetime
import config

class TransactionsTab:
    """Transactions tab for issue/return operations"""
    
    def __init__(self, parent):
        self.parent = parent
        self.transaction_manager = parent.transaction_manager
        self.book_manager = parent.book_manager
        self.member_manager = parent.member_manager
    
    def show(self):
        """Display transactions tab"""
        self.parent.clear_main_frame()
        
        ctk.CTkLabel(self.parent.main_frame, text="Issue / Return Books",
                    font=("Arial", 28, "bold")).pack(pady=20)
        
        # Create tabs for Issue and Return
        tabview = ctk.CTkTabview(self.parent.main_frame)
        tabview.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Issue Tab
        issue_tab = tabview.add("Issue Book")
        self.create_issue_section(issue_tab)
        
        # Return Tab
        return_tab = tabview.add("Return Book")
        self.create_return_section(return_tab)
        
        # Issued Books Tab
        issued_tab = tabview.add("Issued Books")
        self.create_issued_books_section(issued_tab)
        
        # Overdue Books Tab
        overdue_tab = tabview.add("Overdue Books")
        self.create_overdue_books_section(overdue_tab)
    
    def create_issue_section(self, parent):
        """Create book issue section"""
        frame = ctk.CTkFrame(parent)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Book Selection
        ctk.CTkLabel(frame, text="Select Book:", font=("Arial", 16)).pack(pady=10)
        
        books = self.book_manager.get_available_books()
        book_options = [f"{b.book_id} - {b.title} by {b.author}" for b in books]
        
        self.selected_book = ctk.CTkComboBox(frame, values=book_options, width=400)
        self.selected_book.pack(pady=10)
        
        # Member Selection
        ctk.CTkLabel(frame, text="Select Member:", font=("Arial", 16)).pack(pady=10)
        
        members = self.member_manager.get_active_members()
        member_options = [f"{m.member_id} - {m.name} ({m.email})" for m in members]
        
        self.selected_member = ctk.CTkComboBox(frame, values=member_options, width=400)
        self.selected_member.pack(pady=10)
        
        # Issue Button
        def issue_book_action():
            try:
                book_id = int(self.selected_book.get().split(' - ')[0])
                member_id = int(self.selected_member.get().split(' - ')[0])
                
                success, message = self.transaction_manager.issue_book(book_id, member_id)
                
                if success:
                    messagebox.showinfo("Success", message)
                    # Refresh book options
                    books = self.book_manager.get_available_books()
                    book_options = [f"{b.book_id} - {b.title} by {b.author}" for b in books]
                    self.selected_book.configure(values=book_options)
                else:
                    messagebox.showerror("Error", message)
            except Exception as e:
                messagebox.showerror("Error", "Please select both book and member")
        
        ctk.CTkButton(frame, text="Issue Book", command=issue_book_action,
                     width=200, height=40, font=("Arial", 14)).pack(pady=30)
    
    def create_return_section(self, parent):
        """Create book return section"""
        frame = ctk.CTkFrame(parent)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Search transaction
        ctk.CTkLabel(frame, text="Search Transaction / Book / Member:",
                    font=("Arial", 16)).pack(pady=10)
        
        search_entry = ctk.CTkEntry(frame, placeholder_text="Enter transaction ID, book name, or member name...",
                                   width=400)
        search_entry.pack(pady=10)
        
        # Results table
        table_frame = ctk.CTkFrame(frame)
        table_frame.pack(pady=10, fill="both", expand=True)
        
        columns = ("Trans ID", "Book", "Member", "Issue Date", "Due Date", "Status")
        self.return_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
        
        for col in columns:
            self.return_tree.heading(col, text=col)
            self.return_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.return_tree.yview)
        self.return_tree.configure(yscrollcommand=scrollbar.set)
        self.return_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        def search_transactions():
            search_term = search_entry.get()
            if search_term:
                transactions = self.transaction_manager.search_transactions(search_term)
            else:
                transactions = self.transaction_manager.get_issued_transactions()
            
            # Clear existing
            for item in self.return_tree.get_children():
                self.return_tree.delete(item)
            
            # Insert data
            for trans in transactions:
                if trans[7] == 'Issued':  # Only show issued books
                    self.return_tree.insert("", "end", values=(
                        trans[0], trans[8], trans[10], trans[3], trans[4], trans[7]
                    ))
        
        # Search button
        ctk.CTkButton(frame, text="Search", command=search_transactions,
                     width=150).pack(pady=10)
        
        # Return button
        def return_book_action():
            selected = self.return_tree.selection()
            if not selected:
                messagebox.showwarning("Warning", "Please select a transaction")
                return
            
            transaction_id = self.return_tree.item(selected[0])['values'][0]
            
            success, message, fine = self.transaction_manager.return_book(transaction_id)
            
            if success:
                messagebox.showinfo("Success", message)
                search_transactions()  # Refresh list
            else:
                messagebox.showerror("Error", message)
        
        ctk.CTkButton(frame, text="Return Selected Book",
                     command=return_book_action,
                     width=200, height=40, font=("Arial", 14),
                     fg_color="green", hover_color="darkgreen").pack(pady=20)
        
        # Load initial data
        search_transactions()
    
    def create_issued_books_section(self, parent):
        """Create issued books list section"""
        frame = ctk.CTkFrame(parent)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="Currently Issued Books",
                    font=("Arial", 20, "bold")).pack(pady=10)
        
        # Table
        table_frame = ctk.CTkFrame(frame)
        table_frame.pack(pady=10, fill="both", expand=True)
        
        columns = ("Trans ID", "Book", "Author", "Member", "Phone", "Issue Date", "Due Date")
        issued_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            issued_tree.heading(col, text=col)
            issued_tree.column(col, width=110)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=issued_tree.yview)
        issued_tree.configure(yscrollcommand=scrollbar.set)
        issued_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Load issued books
        transactions = self.transaction_manager.get_issued_transactions()
        for trans in transactions:
            issued_tree.insert("", "end", values=(
                trans[0], trans[8], trans[9], trans[11], trans[13], trans[3], trans[4]
            ))
    
    def create_overdue_books_section(self, parent):
        """Create overdue books list section"""
        frame = ctk.CTkFrame(parent)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="Overdue Books",
                    font=("Arial", 20, "bold"),
                    text_color="red").pack(pady=10)
        
        # Table
        table_frame = ctk.CTkFrame(frame)
        table_frame.pack(pady=10, fill="both", expand=True)
        
        columns = ("Trans ID", "Book", "Author", "Member", "Email", "Phone", "Due Date", "Days Overdue")
        overdue_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            overdue_tree.heading(col, text=col)
            overdue_tree.column(col, width=110)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=overdue_tree.yview)
        overdue_tree.configure(yscrollcommand=scrollbar.set)
        overdue_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Load overdue books
        transactions = self.transaction_manager.get_overdue_transactions()
        current_date = datetime.now()
        
        for trans in transactions:
            due_date = datetime.strptime(trans[4], config.DATE_FORMAT)
            days_overdue = (current_date - due_date).days
            
            overdue_tree.insert("", "end", values=(
                trans[0], trans[8], trans[9], trans[10], trans[11], trans[12],
                trans[4], days_overdue
            ))
