#!/usr/bin/env python3
"""
Command Line Expense Tracker
A professional expense management application for terminal usage.

Author: CYBERVEX
Copyright: © 2025 CYBERVEX. All rights reserved.
Version: 1.0.0
"""

import argparse
import json
import os
import csv
from datetime import datetime, date
from typing import Dict, List, Optional, Any
import sys


class ExpenseTracker:
    """Main class for managing expenses with JSON persistence."""
    
    def __init__(self, data_file: str = "expenses.json"):
        self.data_file = data_file
        self.expenses = self._load_expenses()
        self.categories = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Healthcare", "Other"]
    
    def _load_expenses(self) -> Dict[str, Any]:
        """Load expenses from JSON file or create empty structure."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    # Ensure required keys exist
                    if 'expenses' not in data:
                        data['expenses'] = []
                    if 'budget' not in data:
                        data['budget'] = {}
                    return data
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading data file: {e}")
                return {"expenses": [], "budget": {}}
        return {"expenses": [], "budget": {}}
    
    def _save_expenses(self) -> None:
        """Save expenses to JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.expenses, f, indent=2, default=str)
        except IOError as e:
            print(f"Error saving data: {e}")
            sys.exit(1)
    
    def _get_next_id(self) -> int:
        """Generate next unique expense ID."""
        if not self.expenses['expenses']:
            return 1
        return max(expense['id'] for expense in self.expenses['expenses']) + 1
    
    def _validate_amount(self, amount: str) -> float:
        """Validate and convert amount to float."""
        try:
            amount_float = float(amount)
            if amount_float <= 0:
                raise ValueError("Amount must be positive")
            return round(amount_float, 2)
        except ValueError:
            raise ValueError("Invalid amount format")
    
    def _validate_category(self, category: str) -> str:
        """Validate expense category."""
        if category not in self.categories:
            raise ValueError(f"Invalid category. Choose from: {', '.join(self.categories)}")
        return category
    
    def _find_expense(self, expense_id: int) -> Optional[Dict]:
        """Find expense by ID."""
        for expense in self.expenses['expenses']:
            if expense['id'] == expense_id:
                return expense
        return None
    def add_expense(self, description: str, amount: str, category: str) -> None:
        """Add a new expense."""
        try:
            validated_amount = self._validate_amount(amount)
            validated_category = self._validate_category(category)
            
            expense = {
                "id": self._get_next_id(),
                "description": description.strip(),
                "amount": validated_amount,
                "category": validated_category,
                "date": date.today().isoformat()
            }
            
            self.expenses['expenses'].append(expense)
            self._save_expenses()
            
            print(f"[SUCCESS] Expense added successfully (ID: {expense['id']})")
            print(f"  {expense['description']} - ₹{expense['amount']:.2f} ({expense['category']})")
            
            # Check budget warning
            self._check_budget_warning(expense['date'])
            
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
    
    def update_expense(self, expense_id: int, description: str = None, 
                      amount: str = None, category: str = None) -> None:
        """Update an existing expense."""
        expense = self._find_expense(expense_id)
        if not expense:
            print(f"Error: Expense with ID {expense_id} not found")
            sys.exit(1)
        
        try:
            if description is not None:
                expense['description'] = description.strip()
            if amount is not None:
                expense['amount'] = self._validate_amount(amount)
            if category is not None:
                expense['category'] = self._validate_category(category)
            
            self._save_expenses()
            print(f"[SUCCESS] Expense {expense_id} updated successfully")
            print(f"  {expense['description']} - ₹{expense['amount']:.2f} ({expense['category']})")
            
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
    
    def delete_expense(self, expense_id: int) -> None:
        """Delete an expense by ID."""
        expense = self._find_expense(expense_id)
        if not expense:
            print(f"Error: Expense with ID {expense_id} not found")
            sys.exit(1)
        
        self.expenses['expenses'] = [e for e in self.expenses['expenses'] if e['id'] != expense_id]
        self._save_expenses()
        print(f"[SUCCESS] Expense {expense_id} deleted successfully")
    
    def list_expenses(self, category: str = None) -> None:
        """List all expenses or filter by category."""
        expenses = self.expenses['expenses']
        
        if category:
            category = self._validate_category(category)
            expenses = [e for e in expenses if e['category'] == category]
            print(f"\n[EXPENSES] {category} Category:")
        else:
            print(f"\n[EXPENSES] All Expenses:")
        
        if not expenses:
            print("  No expenses found.")
            return
        
        # Sort by date (newest first)
        expenses.sort(key=lambda x: x['date'], reverse=True)
        
        print(f"{'ID':<4} {'Date':<12} {'Description':<25} {'Category':<15} {'Amount':<10}")
        print("-" * 70)
        
        for expense in expenses:
            print(f"{expense['id']:<4} {expense['date']:<12} "
                  f"{expense['description'][:24]:<25} {expense['category']:<15} "
                  f"₹{expense['amount']:<9.2f}")
    
    def show_summary(self) -> None:
        """Show total summary of all expenses."""
        expenses = self.expenses['expenses']
        
        if not expenses:
            print("No expenses recorded.")
            return
        
        total = sum(expense['amount'] for expense in expenses)
        
        # Category breakdown
        category_totals = {}
        for expense in expenses:
            category = expense['category']
            category_totals[category] = category_totals.get(category, 0) + expense['amount']
        
        print(f"\n[SUMMARY] Expense Summary:")
        print(f"Total Expenses: ₹{total:.2f}")
        print(f"Number of Expenses: {len(expenses)}")
        
        print(f"\n[BREAKDOWN] By Category:")
        for category, amount in sorted(category_totals.items()):
            percentage = (amount / total) * 100
            print(f"  {category:<15}: ₹{amount:>8.2f} ({percentage:>5.1f}%)")
    def show_monthly_summary(self, month: int, year: int = None) -> None:
        """Show summary for a specific month."""
        if year is None:
            year = date.today().year
        
        if not (1 <= month <= 12):
            print("Error: Month must be between 1 and 12")
            sys.exit(1)
        
        # Filter expenses for the specified month/year
        monthly_expenses = []
        for expense in self.expenses['expenses']:
            expense_date = datetime.fromisoformat(expense['date']).date()
            if expense_date.month == month and expense_date.year == year:
                monthly_expenses.append(expense)
        
        month_name = datetime(year, month, 1).strftime("%B")
        print(f"\n[MONTHLY] {month_name} {year} Summary:")
        
        if not monthly_expenses:
            print("  No expenses for this month.")
            return
        
        total = sum(expense['amount'] for expense in monthly_expenses)
        
        # Category breakdown
        category_totals = {}
        for expense in monthly_expenses:
            category = expense['category']
            category_totals[category] = category_totals.get(category, 0) + expense['amount']
        
        print(f"Total Expenses: ₹{total:.2f}")
        print(f"Number of Expenses: {len(monthly_expenses)}")
        
        print(f"\n[BREAKDOWN] By Category:")
        for category, amount in sorted(category_totals.items()):
            percentage = (amount / total) * 100
            print(f"  {category:<15}: ₹{amount:>8.2f} ({percentage:>5.1f}%)")
        
        # Check against budget
        month_key = f"{year}-{month:02d}"
        if month_key in self.expenses['budget']:
            budget = self.expenses['budget'][month_key]
            remaining = budget - total
            if remaining >= 0:
                print(f"\n[BUDGET] Status: ₹{remaining:.2f} remaining (Budget: ₹{budget:.2f})")
            else:
                print(f"\n[WARNING] Budget Status: ₹{abs(remaining):.2f} over budget (Budget: ₹{budget:.2f})")
    
    def set_budget(self, month: int, year: int, amount: str) -> None:
        """Set monthly budget."""
        if not (1 <= month <= 12):
            print("Error: Month must be between 1 and 12")
            sys.exit(1)
        
        try:
            budget_amount = self._validate_amount(amount)
            month_key = f"{year}-{month:02d}"
            self.expenses['budget'][month_key] = budget_amount
            self._save_expenses()
            
            month_name = datetime(year, month, 1).strftime("%B")
            print(f"[SUCCESS] Budget set for {month_name} {year}: ₹{budget_amount:.2f}")
            
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
    
    def _check_budget_warning(self, expense_date: str) -> None:
        """Check if current month expenses exceed budget."""
        expense_dt = datetime.fromisoformat(expense_date).date()
        month_key = f"{expense_dt.year}-{expense_dt.month:02d}"
        
        if month_key not in self.expenses['budget']:
            return
        
        budget = self.expenses['budget'][month_key]
        
        # Calculate current month total
        monthly_total = 0
        for expense in self.expenses['expenses']:
            exp_date = datetime.fromisoformat(expense['date']).date()
            if exp_date.month == expense_dt.month and exp_date.year == expense_dt.year:
                monthly_total += expense['amount']
        
        if monthly_total > budget:
            overage = monthly_total - budget
            print(f"[WARNING] Budget Alert: You've exceeded your monthly budget by ₹{overage:.2f}")
    
    def export_to_csv(self, filename: str = None) -> None:
        """Export all expenses to CSV file."""
        if filename is None:
            filename = f"expenses_export_{date.today().isoformat()}.csv"
        
        if not filename.endswith('.csv'):
            filename += '.csv'
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['ID', 'Date', 'Description', 'Category', 'Amount']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for expense in sorted(self.expenses['expenses'], key=lambda x: x['date']):
                    writer.writerow({
                        'ID': expense['id'],
                        'Date': expense['date'],
                        'Description': expense['description'],
                        'Category': expense['category'],
                        'Amount': expense['amount']
                    })
            
            print(f"[SUCCESS] Expenses exported to {filename}")
            print(f"  {len(self.expenses['expenses'])} expenses exported")
            
        except IOError as e:
            print(f"Error exporting to CSV: {e}")
            sys.exit(1)
def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        description="Command Line Expense Tracker - Manage your personal expenses efficiently",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s add "Lunch at cafe" 12.50 Food
  %(prog)s update 1 --amount 15.00
  %(prog)s delete 1
  %(prog)s list
  %(prog)s list --category Food
  %(prog)s summary
  %(prog)s summary --month 3
  %(prog)s budget 3 2024 500.00
  %(prog)s export expenses_march.csv

© 2025 CYBERVEX. All rights reserved.
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add expense
    add_parser = subparsers.add_parser('add', help='Add a new expense')
    add_parser.add_argument('description', help='Expense description')
    add_parser.add_argument('amount', help='Expense amount')
    add_parser.add_argument('category', help='Expense category')
    
    # Update expense
    update_parser = subparsers.add_parser('update', help='Update an existing expense')
    update_parser.add_argument('id', type=int, help='Expense ID to update')
    update_parser.add_argument('--description', help='New description')
    update_parser.add_argument('--amount', help='New amount')
    update_parser.add_argument('--category', help='New category')
    
    # Delete expense
    delete_parser = subparsers.add_parser('delete', help='Delete an expense')
    delete_parser.add_argument('id', type=int, help='Expense ID to delete')
    
    # List expenses
    list_parser = subparsers.add_parser('list', help='List all expenses')
    list_parser.add_argument('--category', help='Filter by category')
    
    # Summary
    summary_parser = subparsers.add_parser('summary', help='Show expense summary')
    summary_parser.add_argument('--month', type=int, help='Show summary for specific month (1-12)')
    summary_parser.add_argument('--year', type=int, help='Year for monthly summary (default: current year)')
    
    # Budget
    budget_parser = subparsers.add_parser('budget', help='Set monthly budget')
    budget_parser.add_argument('month', type=int, help='Month (1-12)')
    budget_parser.add_argument('year', type=int, help='Year')
    budget_parser.add_argument('amount', help='Budget amount')
    
    # Export
    export_parser = subparsers.add_parser('export', help='Export expenses to CSV')
    export_parser.add_argument('filename', nargs='?', help='Output filename (optional)')
    
    return parser


def main():
    """Main application entry point."""
    parser = create_parser()
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Initialize expense tracker
    tracker = ExpenseTracker()
    
    try:
        if args.command == 'add':
            tracker.add_expense(args.description, args.amount, args.category)
        
        elif args.command == 'update':
            if not any([args.description, args.amount, args.category]):
                print("Error: At least one field must be provided for update")
                sys.exit(1)
            tracker.update_expense(args.id, args.description, args.amount, args.category)
        
        elif args.command == 'delete':
            tracker.delete_expense(args.id)
        
        elif args.command == 'list':
            tracker.list_expenses(args.category)
        
        elif args.command == 'summary':
            if args.month:
                tracker.show_monthly_summary(args.month, args.year)
            else:
                tracker.show_summary()
        
        elif args.command == 'budget':
            tracker.set_budget(args.month, args.year, args.amount)
        
        elif args.command == 'export':
            tracker.export_to_csv(args.filename)
    
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()