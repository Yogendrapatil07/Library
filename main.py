"""
Library Automation System
Main Entry Point

This is the main entry point for the Library Automation System.
Run this file to start the application.

Author: Library Management System Team
Version: 1.0.0
"""

import sys
import os
from tkinter import messagebox

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_modules = {
        'customtkinter': 'customtkinter',
    }
    
    missing_modules = []
    
    for module_name, package_name in required_modules.items():
        try:
            __import__(module_name)
        except ImportError:
            missing_modules.append(package_name)
    
    if missing_modules:
        error_msg = (
            "Missing required dependencies!\n\n"
            "Please install the following packages:\n" +
            "\n".join(f"  - {module}" for module in missing_modules) +
            "\n\nRun: pip install " + " ".join(missing_modules)
        )
        print(error_msg)
        try:
            messagebox.showerror("Missing Dependencies", error_msg)
        except:
            pass
        return False
    
    return True

def initialize_system():
    """Initialize the library system database"""
    try:
        from db import initialize_database
        
        print("Initializing Library Automation System...")
        
        if initialize_database():
            print("✓ Database initialized successfully")
            return True
        else:
            print("✗ Failed to initialize database")
            return False
    
    except Exception as e:
        print(f"Error during initialization: {e}")
        return False

def main():
    """Main function to run the application"""
    print("=" * 60)
    print("      LIBRARY AUTOMATION SYSTEM")
    print("=" * 60)
    print()
    
    # Check dependencies
    if not check_dependencies():
        input("\nPress Enter to exit...")
        return
    
    # Initialize database
    if not initialize_system():
        input("\nPress Enter to exit...")
        return
    
    print("\nStarting GUI application...")
    print("\nDefault Login Credentials:")
    print("  Username: admin")
    print("  Password: admin123")
    print()
    
    try:
        from gui import LibraryGUI
        
        # Create and run the application
        app = LibraryGUI()
        app.run()
    
    except Exception as e:
        print(f"\nError starting application: {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
