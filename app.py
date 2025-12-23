#!/usr/bin/env python3
"""
Expense Tracker Web Application
A modern, responsive web app for expense tracking with Flask backend.

Author: CYBERVEX
Copyright: © 2025 CYBERVEX. All rights reserved.
Version: 1.0.0
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import json
import os
import csv
from datetime import datetime, date
from typing import Dict, List, Optional, Any
import io

app = Flask(__name__)
app.secret_key = 'expense_tracker_secret_key_2024'

class ExpenseTrackerWeb:
    """Backend class for web expense tracking."""
    
    def __init__(self, data_file: str = "expenses.json"):
        self.data_file = data_file
        self.expenses = self._load_expenses()
        self.categories = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Healthcare", "Other"]
    
    def _load_expenses(self) -> Dict[str, Any]:
        """Load expenses from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    if 'expenses' not in data:
                        data['expenses'] = []
                    if 'budget' not in data:
                        data['budget'] = {}
                    return data
            except (json.JSONDecodeError, IOError):
                return {"expenses": [], "budget": {}}
        return {"expenses": [], "budget": {}}
    
    def _save_expenses(self) -> None:
        """Save expenses to JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.expenses, f, indent=2, default=str)
        except IOError as e:
            raise Exception(f"Failed to save data: {e}")
    
    def _get_next_id(self) -> int:
        """Generate next unique expense ID."""
        if not self.expenses['expenses']:
            return 1
        return max(expense['id'] for expense in self.expenses['expenses']) + 1
    
    def add_expense(self, description: str, amount: float, category: str) -> Dict:
        """Add a new expense."""
        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        if category not in self.categories:
            raise ValueError(f"Invalid category. Choose from: {', '.join(self.categories)}")
        
        expense = {
            "id": self._get_next_id(),
            "description": description.strip(),
            "amount": round(amount, 2),
            "category": category,
            "date": date.today().isoformat()
        }
        
        self.expenses['expenses'].append(expense)
        self._save_expenses()
        
        return expense
    
    def update_expense(self, expense_id: int, description: str = None, 
                      amount: float = None, category: str = None) -> Dict:
        """Update an existing expense."""
        expense = self._find_expense(expense_id)
        if not expense:
            raise ValueError(f"Expense with ID {expense_id} not found")
        
        if description is not None:
            expense['description'] = description.strip()
        if amount is not None:
            if amount <= 0:
                raise ValueError("Amount must be positive")
            expense['amount'] = round(amount, 2)
        if category is not None:
            if category not in self.categories:
                raise ValueError(f"Invalid category. Choose from: {', '.join(self.categories)}")
            expense['category'] = category
        
        self._save_expenses()
        return expense
    
    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense by ID."""
        expense = self._find_expense(expense_id)
        if not expense:
            raise ValueError(f"Expense with ID {expense_id} not found")
        
        self.expenses['expenses'] = [e for e in self.expenses['expenses'] if e['id'] != expense_id]
        self._save_expenses()
        return True
    
    def _find_expense(self, expense_id: int) -> Optional[Dict]:
        """Find expense by ID."""
        for expense in self.expenses['expenses']:
            if expense['id'] == expense_id:
                return expense
        return None
    
    def get_expenses(self, category: str = None) -> List[Dict]:
        """Get all expenses or filter by category."""
        expenses = self.expenses['expenses']
        
        if category and category != "All":
            expenses = [e for e in expenses if e['category'] == category]
        
        # Sort by date (newest first)
        return sorted(expenses, key=lambda x: x['date'], reverse=True)
    
    def get_summary(self, month: int = None, year: int = None) -> Dict:
        """Get expense summary."""
        expenses = self.expenses['expenses']
        
        if month and year:
            expenses = [
                e for e in expenses
                if datetime.fromisoformat(e['date']).date().month == month
                and datetime.fromisoformat(e['date']).date().year == year
            ]
        
        if not expenses:
            return {
                "total": 0,
                "count": 0,
                "categories": {},
                "recent": []
            }
        
        total = sum(expense['amount'] for expense in expenses)
        
        # Category breakdown
        category_totals = {}
        for expense in expenses:
            category = expense['category']
            category_totals[category] = category_totals.get(category, 0) + expense['amount']
        
        # Recent expenses
        recent = sorted(expenses, key=lambda x: x['date'], reverse=True)[:5]
        
        return {
            "total": total,
            "count": len(expenses),
            "categories": category_totals,
            "recent": recent
        }
    
    def set_budget(self, month: int, year: int, amount: float) -> None:
        """Set monthly budget."""
        if not (1 <= month <= 12):
            raise ValueError("Month must be between 1 and 12")
        
        if amount <= 0:
            raise ValueError("Budget amount must be positive")
        
        month_key = f"{year}-{month:02d}"
        self.expenses['budget'][month_key] = round(amount, 2)
        self._save_expenses()
    
    def get_budget_status(self) -> List[Dict]:
        """Get budget status for all months."""
        budget_status = []
        
        for month_key, budget in sorted(self.expenses['budget'].items()):
            year, month = month_key.split('-')
            year, month = int(year), int(month)
            
            # Calculate spent amount for this month
            spent = 0
            for expense in self.expenses['expenses']:
                exp_date = datetime.fromisoformat(expense['date']).date()
                if f"{exp_date.year}-{exp_date.month:02d}" == month_key:
                    spent += expense['amount']
            
            remaining = budget - spent
            percentage = (spent / budget) * 100 if budget > 0 else 0
            
            budget_status.append({
                "month_key": month_key,
                "month_name": datetime(year, month, 1).strftime("%B %Y"),
                "budget": budget,
                "spent": spent,
                "remaining": remaining,
                "percentage": percentage,
                "over_budget": remaining < 0
            })
        
        return budget_status

# Initialize the expense tracker
tracker = ExpenseTrackerWeb()

@app.route('/')
def index():
    """Main dashboard page."""
    summary = tracker.get_summary()
    recent_expenses = tracker.get_expenses()[:10]
    budget_status = tracker.get_budget_status()
    
    return render_template('index.html', 
                         summary=summary, 
                         recent_expenses=recent_expenses,
                         budget_status=budget_status[:3])  # Show only recent 3 budgets

@app.route('/expenses')
def expenses():
    """Expenses list page."""
    category = request.args.get('category', 'All')
    expenses_list = tracker.get_expenses(category)
    
    return render_template('expenses.html', 
                         expenses=expenses_list, 
                         categories=tracker.categories,
                         selected_category=category)

@app.route('/add_expense', methods=['GET', 'POST'])
def add_expense():
    """Add expense page."""
    if request.method == 'POST':
        try:
            description = request.form['description']
            amount = float(request.form['amount'])
            category = request.form['category']
            
            expense = tracker.add_expense(description, amount, category)
            flash(f'Expense added successfully: {description} - ₹{amount:.2f}', 'success')
            return redirect(url_for('expenses'))
            
        except (ValueError, Exception) as e:
            flash(f'Error: {str(e)}', 'error')
    
    return render_template('add_expense.html', categories=tracker.categories)

@app.route('/edit_expense/<int:expense_id>', methods=['GET', 'POST'])
def edit_expense(expense_id):
    """Edit expense page."""
    expense = tracker._find_expense(expense_id)
    if not expense:
        flash('Expense not found', 'error')
        return redirect(url_for('expenses'))
    
    if request.method == 'POST':
        try:
            description = request.form['description']
            amount = float(request.form['amount'])
            category = request.form['category']
            
            tracker.update_expense(expense_id, description, amount, category)
            flash(f'Expense updated successfully', 'success')
            return redirect(url_for('expenses'))
            
        except (ValueError, Exception) as e:
            flash(f'Error: {str(e)}', 'error')
    
    return render_template('edit_expense.html', expense=expense, categories=tracker.categories)

@app.route('/delete_expense/<int:expense_id>')
def delete_expense(expense_id):
    """Delete expense."""
    try:
        tracker.delete_expense(expense_id)
        flash('Expense deleted successfully', 'success')
    except ValueError as e:
        flash(f'Error: {str(e)}', 'error')
    
    return redirect(url_for('expenses'))

@app.route('/summary')
def summary():
    """Summary page."""
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    
    if not year:
        year = date.today().year
    
    summary_data = tracker.get_summary(month, year)
    
    return render_template('summary.html', 
                         summary=summary_data,
                         month=month,
                         year=year,
                         current_year=date.today().year)

@app.route('/budget', methods=['GET', 'POST'])
def budget():
    """Budget management page."""
    if request.method == 'POST':
        try:
            month = int(request.form['month'])
            year = int(request.form['year'])
            amount = float(request.form['amount'])
            
            tracker.set_budget(month, year, amount)
            month_name = datetime(year, month, 1).strftime("%B")
            flash(f'Budget set for {month_name} {year}: ₹{amount:.2f}', 'success')
            
        except (ValueError, Exception) as e:
            flash(f'Error: {str(e)}', 'error')
    
    budget_status = tracker.get_budget_status()
    
    return render_template('budget.html', 
                         budget_status=budget_status,
                         current_year=date.today().year)

@app.route('/export')
def export_csv():
    """Export expenses to CSV."""
    expenses = tracker.get_expenses()
    
    if not expenses:
        flash('No expenses to export', 'error')
        return redirect(url_for('expenses'))
    
    # Create CSV content
    output = io.StringIO()
    fieldnames = ['ID', 'Date', 'Description', 'Category', 'Amount']
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    
    writer.writeheader()
    for expense in expenses:
        writer.writerow({
            'ID': expense['id'],
            'Date': expense['date'],
            'Description': expense['description'],
            'Category': expense['category'],
            'Amount': expense['amount']
        })
    
    csv_content = output.getvalue()
    output.close()
    
    # Return CSV as download
    from flask import Response
    return Response(
        csv_content,
        mimetype='text/csv',
        headers={'Content-Disposition': f'attachment; filename=expenses_{date.today().isoformat()}.csv'}
    )

# API endpoints for AJAX requests
@app.route('/api/expenses')
def api_expenses():
    """API endpoint for expenses."""
    category = request.args.get('category', 'All')
    expenses_list = tracker.get_expenses(category)
    return jsonify(expenses_list)

@app.route('/api/summary')
def api_summary():
    """API endpoint for summary."""
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    summary_data = tracker.get_summary(month, year)
    return jsonify(summary_data)

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    if not os.path.exists('templates'):
        os.makedirs('templates')
    if not os.path.exists('static'):
        os.makedirs('static')
    
    print("🚀 Starting Expense Tracker Web Application...")
    print("📱 Access the app at: http://localhost:5000")
    print("🔄 The server will auto-reload on code changes")
    
    app.run(debug=True, host='0.0.0.0', port=5000)