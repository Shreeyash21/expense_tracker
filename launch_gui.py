#!/usr/bin/env python3
"""
Simple launcher for the Expense Tracker GUI
"""

import sys
import os

def main():
    """Launch the GUI application."""
    try:
        # Import and run the GUI
        from expense_tracker_gui import ExpenseTrackerGUI
        
        print("Starting Expense Tracker GUI...")
        app = ExpenseTrackerGUI()
        app.run()
        
    except ImportError as e:
        print(f"Error: Missing required modules - {e}")
        print("Please ensure all required Python modules are installed.")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()