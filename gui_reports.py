"""
GUI Reports Module
Handles reports generation and display
"""

import customtkinter as ctk
from tkinter import messagebox, ttk, filedialog
from datetime import datetime

class ReportsTab:
    """Reports tab for generating various reports"""
    
    def __init__(self, parent):
        self.parent = parent
        self.report_generator = parent.report_generator
    
    def show(self):
        """Display reports tab"""
        self.parent.clear_main_frame()
        
        ctk.CTkLabel(self.parent.main_frame, text="Reports & Analytics",
                    font=("Arial", 28, "bold")).pack(pady=20)
        
        # Create tabs for different reports
        tabview = ctk.CTkTabview(self.parent.main_frame)
        tabview.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Summary Report Tab
        summary_tab = tabview.add("Summary")
        self.create_summary_section(summary_tab)
        
        # Category Report Tab
        category_tab = tabview.add("By Category")
        self.create_category_section(category_tab)
        
        # Popular Books Tab
        popular_tab = tabview.add("Popular Books")
        self.create_popular_books_section(popular_tab)
        
        # Export Tab
        export_tab = tabview.add("Export Data")
        self.create_export_section(export_tab)
    
    def create_summary_section(self, parent):
        """Create summary report section"""
        frame = ctk.CTkFrame(parent)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="Library Summary Report",
                    font=("Arial", 22, "bold")).pack(pady=20)
        
        # Get report data
        report = self.report_generator.generate_summary_report()
        
        # Display in a neat format
        report_frame = ctk.CTkFrame(frame)
        report_frame.pack(pady=20, padx=40, fill="both", expand=True)
        
        for key, value in report.items():
            row_frame = ctk.CTkFrame(report_frame)
            row_frame.pack(pady=8, fill="x", padx=20)
            
            ctk.CTkLabel(row_frame, text=f"{key}:",
                        font=("Arial", 16, "bold"),
                        anchor="w").pack(side="left", padx=10)
            
            ctk.CTkLabel(row_frame, text=str(value),
                        font=("Arial", 16),
                        anchor="e").pack(side="right", padx=10)
        
        # Print button
        def print_report():
            report_text = "\n".join([f"{k}: {v}" for k, v in report.items()])
            messagebox.showinfo("Summary Report", report_text)
        
        ctk.CTkButton(frame, text="Print Report", command=print_report,
                     width=200, height=40).pack(pady=20)
    
    def create_category_section(self, parent):
        """Create category-wise report section"""
        frame = ctk.CTkFrame(parent)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="Books by Category",
                    font=("Arial", 22, "bold")).pack(pady=20)
        
        # Table
        table_frame = ctk.CTkFrame(frame)
        table_frame.pack(pady=10, fill="both", expand=True)
        
        columns = ("Category", "Unique Books", "Total Copies")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=200, anchor="center")
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Load data
        category_data = self.report_generator.get_category_wise_books()
        total_books = 0
        total_copies = 0
        
        for row in category_data:
            tree.insert("", "end", values=row)
            total_books += row[1]
            total_copies += row[2]
        
        # Add total row
        tree.insert("", "end", values=("TOTAL", total_books, total_copies))
        
        # Member statistics
        ctk.CTkLabel(frame, text="Members by Type",
                    font=("Arial", 18, "bold")).pack(pady=20)
        
        member_frame = ctk.CTkFrame(frame)
        member_frame.pack(pady=10, fill="x", padx=40)
        
        member_data = self.report_generator.get_member_type_statistics()
        for row in member_data:
            type_frame = ctk.CTkFrame(member_frame)
            type_frame.pack(pady=5, fill="x", padx=20)
            
            ctk.CTkLabel(type_frame, text=f"{row[0]}:",
                        font=("Arial", 14, "bold"),
                        anchor="w").pack(side="left", padx=10)
            
            ctk.CTkLabel(type_frame, text=str(row[1]),
                        font=("Arial", 14),
                        anchor="e").pack(side="right", padx=10)
    
    def create_popular_books_section(self, parent):
        """Create popular books section"""
        frame = ctk.CTkFrame(parent)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="Most Issued Books",
                    font=("Arial", 22, "bold")).pack(pady=20)
        
        # Table
        table_frame = ctk.CTkFrame(frame)
        table_frame.pack(pady=10, fill="both", expand=True)
        
        columns = ("Rank", "Book Title", "Author", "Times Issued")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        tree.column("Rank", width=80, anchor="center")
        tree.column("Book Title", width=300)
        tree.column("Author", width=250)
        tree.column("Times Issued", width=150, anchor="center")
        
        for col in columns:
            tree.heading(col, text=col)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Load data
        popular_books = self.report_generator.get_most_issued_books(20)
        
        for idx, row in enumerate(popular_books, 1):
            tree.insert("", "end", values=(idx, row[0], row[1], row[2]))
        
        if not popular_books:
            tree.insert("", "end", values=("", "No data available", "", ""))
    
    def create_export_section(self, parent):
        """Create export section"""
        frame = ctk.CTkFrame(parent)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="Export Data to CSV",
                    font=("Arial", 22, "bold")).pack(pady=30)
        
        # Export buttons
        export_options = [
            ("Export Books Data", self.export_books),
            ("Export Members Data", self.export_members),
            ("Export Transactions Data", self.export_transactions),
        ]
        
        for btn_text, btn_command in export_options:
            ctk.CTkButton(
                frame,
                text=btn_text,
                command=btn_command,
                width=300,
                height=50,
                font=("Arial", 16)
            ).pack(pady=15)
        
        # Info label
        info_text = ("Export data to CSV files for further analysis\n"
                    "Files will be saved in the application directory")
        ctk.CTkLabel(frame, text=info_text,
                    font=("Arial", 12),
                    text_color="gray").pack(pady=30)
    
    def export_books(self):
        """Export books to CSV"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile="books_report.csv"
        )
        
        if filename:
            success, message = self.report_generator.export_books_to_csv(filename)
            if success:
                messagebox.showinfo("Success", message)
            else:
                messagebox.showerror("Error", message)
    
    def export_members(self):
        """Export members to CSV"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile="members_report.csv"
        )
        
        if filename:
            success, message = self.report_generator.export_members_to_csv(filename)
            if success:
                messagebox.showinfo("Success", message)
            else:
                messagebox.showerror("Error", message)
    
    def export_transactions(self):
        """Export transactions to CSV"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile="transactions_report.csv"
        )
        
        if filename:
            success, message = self.report_generator.export_transactions_to_csv(filename)
            if success:
                messagebox.showinfo("Success", message)
            else:
                messagebox.showerror("Error", message)
