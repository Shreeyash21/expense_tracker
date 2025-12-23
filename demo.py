#!/usr/bin/env python3
"""
Demo script for the Expense Tracker application.
This script demonstrates all the key features.
"""

import subprocess
import sys
import os
import time

def run_command(cmd):
    """Run a command and display the output."""
    print(f"\n$ python expense_tracker.py {cmd}")
    print("-" * 50)
    
    try:
        result = subprocess.run(
            [sys.executable, "expense_tracker.py"] + cmd.split(),
            capture_output=True,
            text=True,
            check=False
        )
        
        if result.stdout:
            print(result.stdout.strip())
        if result.stderr:
            print(f"Error: {result.stderr.strip()}")
        
        time.sleep(1)  # Small delay for readability
        
    except Exception as e:
        print(f"Error running command: {e}")

def main():
    """Run the demo."""
    print("🚀 Expense Tracker Demo")
    print("=" * 50)
    
    # Clean up any existing data file for demo
    if os.path.exists("expenses.json"):
        os.remove("expenses.json")
    
    print("\n1. Adding some sample expenses...")
    run_command('add "Morning coffee" 4.50 Food')
    run_command('add "Bus ticket" 2.75 Travel')
    run_command('add "Grocery shopping" 67.89 Food')
    run_command('add "Netflix subscription" 15.99 Entertainment')
    run_command('add "Phone bill" 45.00 Bills')
    
    print("\n2. Listing all expenses...")
    run_command('list')
    
    print("\n3. Filtering by category...")
    run_command('list --category Food')
    
    print("\n4. Showing total summary...")
    run_command('summary')
    
    print("\n5. Setting a monthly budget...")
    run_command('budget 12 2024 150.00')
    
    print("\n6. Adding an expense that exceeds budget...")
    run_command('add "Expensive dinner" 75.00 Food')
    
    print("\n7. Showing monthly summary...")
    run_command('summary --month 12 --year 2024')
    
    print("\n8. Updating an expense...")
    run_command('update 1 --description "Premium coffee" --amount 6.00')
    
    print("\n9. Exporting to CSV...")
    run_command('export demo_expenses.csv')
    
    print("\n10. Final expense list...")
    run_command('list')
    
    print("\n✅ Demo completed!")
    print("\nFiles created:")
    print("- expenses.json (data storage)")
    print("- demo_expenses.csv (exported data)")

if __name__ == "__main__":
    main()