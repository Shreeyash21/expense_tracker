#!/usr/bin/env python3
"""
Demo script for the Expense Tracker application with Indian Rupee amounts.
This script demonstrates all the key features with realistic INR values.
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
    """Run the demo with Indian Rupee amounts."""
    print("🚀 Expense Tracker Demo - Indian Rupees")
    print("=" * 50)
    
    # Clean up any existing data file for demo
    if os.path.exists("expenses_demo.json"):
        os.remove("expenses_demo.json")
    
    print("\n1. Adding some sample expenses with INR amounts...")
    run_command('add "Morning chai and biscuits" 45.00 Food')
    run_command('add "Auto rickshaw fare" 85.00 Travel')
    run_command('add "Grocery shopping at local market" 1250.00 Food')
    run_command('add "Netflix subscription" 199.00 Entertainment')
    run_command('add "Mobile recharge" 399.00 Bills')
    run_command('add "Lunch at office canteen" 120.00 Food')
    
    print("\n2. Listing all expenses...")
    run_command('list')
    
    print("\n3. Filtering by Food category...")
    run_command('list --category Food')
    
    print("\n4. Showing total summary...")
    run_command('summary')
    
    print("\n5. Setting a monthly budget of ₹15,000...")
    run_command('budget 12 2025 15000.00')
    
    print("\n6. Adding an expensive dinner...")
    run_command('add "Dinner at restaurant" 2500.00 Food')
    
    print("\n7. Showing monthly summary...")
    run_command('summary --month 12 --year 2025')
    
    print("\n8. Updating an expense...")
    run_command('update 1 --description "Premium chai and samosa" --amount 65.00')
    
    print("\n9. Exporting to CSV...")
    run_command('export demo_expenses_inr.csv')
    
    print("\n10. Final expense list...")
    run_command('list')
    
    print("\n✅ Demo completed with Indian Rupee amounts!")
    print("\nSample expenses added:")
    print("- Chai and snacks: ₹45-65")
    print("- Transportation: ₹85")
    print("- Groceries: ₹1,250")
    print("- Subscriptions: ₹199")
    print("- Bills: ₹399")
    print("- Meals: ₹120-2,500")
    print("\nTotal budget: ₹15,000")

if __name__ == "__main__":
    main()