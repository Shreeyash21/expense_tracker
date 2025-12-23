#!/usr/bin/env python3
"""
Expense Tracker GUI - Modern Light Theme
A beautiful graphical interface for the expense tracking application.

Author: CYBERVEX
Copyright: © 2025 CYBERVEX. All rights reserved.
Version: 1.0.0
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
from datetime import datetime, date
from typing import Dict, List, Optional, Any
import threading


class ExpenseTrackerGUI:
    """Modern GUI for expense tracking with light theme."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.data_file = "expenses.json"
        self.expenses = self._load_expenses()
        self.categories = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Healthcare", "Other"]
        
        # Color scheme - Modern light theme
        self.colors = {
            'primary': '#2563eb',      # Blue
            'primary_light': '#3b82f6',
            'secondary': '#64748b',    # Slate
            'success': '#10b981',      # Green
            'warning': '#f59e0b',      # Amber
            'danger': '#ef4444',       # Red
            'background': '#ffffff',   # White
            'surface': '#f8fafc',      # Light gray
            'border': '#e2e8f0',       # Light border
            'text': '#1e293b',         # Dark text
            'text_secondary': '#64748b' # Secondary text
        }
        
        self.setup_window()
        self.create_styles()
        self.create_widgets()
        self.refresh_expense_list()
        
    def setup_window(self):
        """Configure the main window."""
        self.root.title("Expense Tracker - © 2025 CYBERVEX")
        self.root.geometry("1200x800")
        self.root.configure(bg=self.colors['background'])
        self.root.resizable(True, True)
        
        # Center the window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (1200 // 2)
        y = (self.root.winfo_screenheight() // 2) - (800 // 2)
        self.root.geometry(f"1200x800+{x}+{y}")
    
    def create_styles(self):
        """Create custom styles for the modern theme."""
        style = ttk.Style()
        
        # Configure modern button style
        style.configure(
            "Modern.TButton",
            padding=(20, 10),
            font=('Segoe UI', 10),
            borderwidth=0,
            focuscolor='none'
        )
        
        # Primary button
        style.configure(
            "Primary.TButton",
            background=self.colors['primary'],
            foreground='white',
            padding=(20, 10),
            font=('Segoe UI', 10, 'bold'),
            borderwidth=0
        )
        
        # Success button
        style.configure(
            "Success.TButton",
            background=self.colors['success'],
            foreground='white',
            padding=(15, 8),
            font=('Segoe UI', 9),
            borderwidth=0
        )
        
        # Warning button
        style.configure(
            "Warning.TButton",
            background=self.colors['warning'],
            foreground='white',
            padding=(15, 8),
            font=('Segoe UI', 9),
            borderwidth=0
        )
        
        # Danger button
        style.configure(
            "Danger.TButton",
            background=self.colors['danger'],
            foreground='white',
            padding=(15, 8),
            font=('Segoe UI', 9),
            borderwidth=0
        )
        
        # Modern entry style
        style.configure(
            "Modern.TEntry",
            padding=(12, 8),
            font=('Segoe UI', 10),
            borderwidth=1,
            relief='solid'
        )
        
        # Modern combobox style
        style.configure(
            "Modern.TCombobox",
            padding=(12, 8),
            font=('Segoe UI', 10),
            borderwidth=1,
            relief='solid'
        )
        
        # Modern treeview style
        style.configure(
            "Modern.Treeview",
            font=('Segoe UI', 10),
            rowheight=30,
            borderwidth=1,
            relief='solid'
        )
        
        style.configure(
            "Modern.Treeview.Heading",
            font=('Segoe UI', 10, 'bold'),
            padding=(10, 8),
            background=self.colors['surface'],
            foreground=self.colors['text']
        )
    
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
    def _save_expenses(self):
        """Save expenses to JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.expenses, f, indent=2, default=str)
        except IOError as e:
            messagebox.showerror("Error", f"Failed to save data: {e}")
    
    def create_widgets(self):
        """Create and layout all GUI widgets."""
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['background'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        self.create_header(main_frame)
        
        # Content area with notebook (tabs)
        self.create_content_area(main_frame)
        
        # Status bar
        self.create_status_bar(main_frame)
    
    def create_header(self, parent):
        """Create the header section."""
        header_frame = tk.Frame(parent, bg=self.colors['background'], height=80)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="💰 Expense Tracker",
            font=('Segoe UI', 24, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['background']
        )
        title_label.pack(side=tk.LEFT, pady=20)
        
        # Quick stats
        self.stats_frame = tk.Frame(header_frame, bg=self.colors['background'])
        self.stats_frame.pack(side=tk.RIGHT, pady=20)
        
        self.update_quick_stats()
    
    def create_content_area(self, parent):
        """Create the main content area with tabs."""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs
        self.create_expenses_tab()
        self.create_add_expense_tab()
        self.create_summary_tab()
        self.create_budget_tab()
    
    def create_expenses_tab(self):
        """Create the expenses list tab."""
        expenses_frame = tk.Frame(self.notebook, bg=self.colors['background'])
        self.notebook.add(expenses_frame, text="📋 All Expenses")
        
        # Top controls
        controls_frame = tk.Frame(expenses_frame, bg=self.colors['background'])
        controls_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # Filter controls
        filter_frame = tk.Frame(controls_frame, bg=self.colors['background'])
        filter_frame.pack(side=tk.LEFT)
        
        tk.Label(
            filter_frame,
            text="Filter by Category:",
            font=('Segoe UI', 10),
            fg=self.colors['text'],
            bg=self.colors['background']
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.category_filter = ttk.Combobox(
            filter_frame,
            values=["All"] + self.categories,
            state="readonly",
            style="Modern.TCombobox",
            width=15
        )
        self.category_filter.set("All")
        self.category_filter.bind("<<ComboboxSelected>>", self.filter_expenses)
        self.category_filter.pack(side=tk.LEFT, padx=(0, 20))
        
        # Action buttons
        actions_frame = tk.Frame(controls_frame, bg=self.colors['background'])
        actions_frame.pack(side=tk.RIGHT)
        
        ttk.Button(
            actions_frame,
            text="🔄 Refresh",
            command=self.refresh_expense_list,
            style="Modern.TButton"
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            actions_frame,
            text="📤 Export CSV",
            command=self.export_expenses,
            style="Success.TButton"
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            actions_frame,
            text="✏️ Edit Selected",
            command=self.edit_selected_expense,
            style="Warning.TButton"
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            actions_frame,
            text="🗑️ Delete Selected",
            command=self.delete_selected_expense,
            style="Danger.TButton"
        ).pack(side=tk.LEFT)
        
        # Expenses treeview
        tree_frame = tk.Frame(expenses_frame, bg=self.colors['background'])
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Create treeview with scrollbar
        columns = ("ID", "Date", "Description", "Category", "Amount")
        self.expenses_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            style="Modern.Treeview"
        )
        
        # Configure columns
        self.expenses_tree.heading("ID", text="ID")
        self.expenses_tree.heading("Date", text="Date")
        self.expenses_tree.heading("Description", text="Description")
        self.expenses_tree.heading("Category", text="Category")
        self.expenses_tree.heading("Amount", text="Amount")
        
        self.expenses_tree.column("ID", width=60, anchor=tk.CENTER)
        self.expenses_tree.column("Date", width=100, anchor=tk.CENTER)
        self.expenses_tree.column("Description", width=300, anchor=tk.W)
        self.expenses_tree.column("Category", width=120, anchor=tk.CENTER)
        self.expenses_tree.column("Amount", width=100, anchor=tk.E)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.expenses_tree.yview)
        self.expenses_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack treeview and scrollbar
        self.expenses_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    def create_add_expense_tab(self):
        """Create the add expense tab."""
        add_frame = tk.Frame(self.notebook, bg=self.colors['background'])
        self.notebook.add(add_frame, text="➕ Add Expense")
        
        # Center the form
        form_container = tk.Frame(add_frame, bg=self.colors['background'])
        form_container.pack(expand=True)
        
        # Form title
        title_label = tk.Label(
            form_container,
            text="Add New Expense",
            font=('Segoe UI', 18, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['background']
        )
        title_label.pack(pady=(0, 30))
        
        # Form frame with modern styling
        form_frame = tk.Frame(
            form_container,
            bg=self.colors['surface'],
            relief=tk.RAISED,
            bd=1
        )
        form_frame.pack(padx=40, pady=20, ipadx=40, ipady=30)
        
        # Description field
        tk.Label(
            form_frame,
            text="Description:",
            font=('Segoe UI', 11, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['surface']
        ).grid(row=0, column=0, sticky=tk.W, padx=(0, 20), pady=(0, 10))
        
        self.desc_entry = ttk.Entry(
            form_frame,
            font=('Segoe UI', 11),
            width=30,
            style="Modern.TEntry"
        )
        self.desc_entry.grid(row=0, column=1, pady=(0, 20), sticky=tk.W)
        
        # Amount field
        tk.Label(
            form_frame,
            text="Amount (₹):",
            font=('Segoe UI', 11, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['surface']
        ).grid(row=1, column=0, sticky=tk.W, padx=(0, 20), pady=(0, 10))
        
        self.amount_entry = ttk.Entry(
            form_frame,
            font=('Segoe UI', 11),
            width=30,
            style="Modern.TEntry"
        )
        self.amount_entry.grid(row=1, column=1, pady=(0, 20), sticky=tk.W)
        
        # Category field
        tk.Label(
            form_frame,
            text="Category:",
            font=('Segoe UI', 11, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['surface']
        ).grid(row=2, column=0, sticky=tk.W, padx=(0, 20), pady=(0, 10))
        
        self.category_combo = ttk.Combobox(
            form_frame,
            values=self.categories,
            state="readonly",
            font=('Segoe UI', 11),
            width=27,
            style="Modern.TCombobox"
        )
        self.category_combo.grid(row=2, column=1, pady=(0, 30), sticky=tk.W)
        
        # Add button
        add_button = ttk.Button(
            form_frame,
            text="💾 Add Expense",
            command=self.add_expense,
            style="Primary.TButton"
        )
        add_button.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Bind Enter key to add expense
        self.root.bind('<Return>', lambda e: self.add_expense())
    
    def create_summary_tab(self):
        """Create the summary tab."""
        summary_frame = tk.Frame(self.notebook, bg=self.colors['background'])
        self.notebook.add(summary_frame, text="📊 Summary")
        
        # Summary container
        summary_container = tk.Frame(summary_frame, bg=self.colors['background'])
        summary_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Controls
        controls_frame = tk.Frame(summary_container, bg=self.colors['background'])
        controls_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Month/Year selection
        period_frame = tk.Frame(controls_frame, bg=self.colors['background'])
        period_frame.pack(side=tk.LEFT)
        
        tk.Label(
            period_frame,
            text="View Summary for:",
            font=('Segoe UI', 11, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['background']
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.summary_type = ttk.Combobox(
            period_frame,
            values=["All Time", "This Month", "Custom Month"],
            state="readonly",
            style="Modern.TCombobox",
            width=15
        )
        self.summary_type.set("All Time")
        self.summary_type.bind("<<ComboboxSelected>>", self.on_summary_type_change)
        self.summary_type.pack(side=tk.LEFT, padx=(0, 10))
        
        # Month/Year selectors (initially hidden)
        self.month_year_frame = tk.Frame(period_frame, bg=self.colors['background'])
        
        self.month_combo = ttk.Combobox(
            self.month_year_frame,
            values=[f"{i:02d} - {datetime(2024, i, 1).strftime('%B')}" for i in range(1, 13)],
            state="readonly",
            style="Modern.TCombobox",
            width=15
        )
        self.month_combo.pack(side=tk.LEFT, padx=(0, 5))
        
        self.year_combo = ttk.Combobox(
            self.month_year_frame,
            values=[str(year) for year in range(2020, 2030)],
            state="readonly",
            style="Modern.TCombobox",
            width=8
        )
        self.year_combo.set(str(date.today().year))
        self.year_combo.pack(side=tk.LEFT)
        
        # Update button
        ttk.Button(
            controls_frame,
            text="🔄 Update Summary",
            command=self.update_summary,
            style="Primary.TButton"
        ).pack(side=tk.RIGHT)
        
        # Summary display area
        self.summary_text = tk.Text(
            summary_container,
            font=('Consolas', 11),
            bg=self.colors['surface'],
            fg=self.colors['text'],
            relief=tk.RAISED,
            bd=1,
            padx=20,
            pady=20,
            state=tk.DISABLED
        )
        self.summary_text.pack(fill=tk.BOTH, expand=True)
        
        # Initial summary
        self.update_summary()
    def create_budget_tab(self):
        """Create the budget management tab."""
        budget_frame = tk.Frame(self.notebook, bg=self.colors['background'])
        self.notebook.add(budget_frame, text="💰 Budget")
        
        # Budget container
        budget_container = tk.Frame(budget_frame, bg=self.colors['background'])
        budget_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Set Budget Section
        set_budget_frame = tk.LabelFrame(
            budget_container,
            text="Set Monthly Budget",
            font=('Segoe UI', 12, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['background'],
            padx=20,
            pady=20
        )
        set_budget_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Budget form
        budget_form = tk.Frame(set_budget_frame, bg=self.colors['background'])
        budget_form.pack()
        
        tk.Label(
            budget_form,
            text="Month:",
            font=('Segoe UI', 10),
            fg=self.colors['text'],
            bg=self.colors['background']
        ).grid(row=0, column=0, padx=(0, 10), pady=5, sticky=tk.W)
        
        self.budget_month = ttk.Combobox(
            budget_form,
            values=[f"{i:02d} - {datetime(2024, i, 1).strftime('%B')}" for i in range(1, 13)],
            state="readonly",
            style="Modern.TCombobox",
            width=15
        )
        self.budget_month.grid(row=0, column=1, padx=(0, 20), pady=5)
        
        tk.Label(
            budget_form,
            text="Year:",
            font=('Segoe UI', 10),
            fg=self.colors['text'],
            bg=self.colors['background']
        ).grid(row=0, column=2, padx=(0, 10), pady=5, sticky=tk.W)
        
        self.budget_year = ttk.Combobox(
            budget_form,
            values=[str(year) for year in range(2020, 2030)],
            state="readonly",
            style="Modern.TCombobox",
            width=8
        )
        self.budget_year.set(str(date.today().year))
        self.budget_year.grid(row=0, column=3, padx=(0, 20), pady=5)
        
        tk.Label(
            budget_form,
            text="Amount (₹):",
            font=('Segoe UI', 10),
            fg=self.colors['text'],
            bg=self.colors['background']
        ).grid(row=0, column=4, padx=(0, 10), pady=5, sticky=tk.W)
        
        self.budget_amount = ttk.Entry(
            budget_form,
            style="Modern.TEntry",
            width=12
        )
        self.budget_amount.grid(row=0, column=5, padx=(0, 20), pady=5)
        
        ttk.Button(
            budget_form,
            text="💾 Set Budget",
            command=self.set_budget,
            style="Primary.TButton"
        ).grid(row=0, column=6, pady=5)
        
        # Budget Status Section
        status_frame = tk.LabelFrame(
            budget_container,
            text="Budget Status",
            font=('Segoe UI', 12, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['background'],
            padx=20,
            pady=20
        )
        status_frame.pack(fill=tk.BOTH, expand=True)
        
        self.budget_status_text = tk.Text(
            status_frame,
            font=('Consolas', 11),
            bg=self.colors['surface'],
            fg=self.colors['text'],
            relief=tk.RAISED,
            bd=1,
            padx=20,
            pady=20,
            state=tk.DISABLED,
            height=15
        )
        self.budget_status_text.pack(fill=tk.BOTH, expand=True)
        
        self.update_budget_status()
    
    def create_status_bar(self, parent):
        """Create the status bar."""
        self.status_bar = tk.Frame(parent, bg=self.colors['surface'], height=30)
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        self.status_bar.pack_propagate(False)
        
        self.status_label = tk.Label(
            self.status_bar,
            text="Ready",
            font=('Segoe UI', 9),
            fg=self.colors['text_secondary'],
            bg=self.colors['surface']
        )
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Copyright info
        copyright_info = tk.Label(
            self.status_bar,
            text="© 2025 CYBERVEX",
            font=('Segoe UI', 9),
            fg=self.colors['text_secondary'],
            bg=self.colors['surface']
        )
        copyright_info.pack(side=tk.RIGHT, padx=10, pady=5)
        
        # Data file info
        data_info = tk.Label(
            self.status_bar,
            text=f"Data: {self.data_file}",
            font=('Segoe UI', 9),
            fg=self.colors['text_secondary'],
            bg=self.colors['surface']
        )
        data_info.pack(side=tk.RIGHT, padx=10, pady=5)
    def update_quick_stats(self):
        """Update the quick stats in the header."""
        # Clear existing stats
        for widget in self.stats_frame.winfo_children():
            widget.destroy()
        
        total_expenses = len(self.expenses['expenses'])
        total_amount = sum(expense['amount'] for expense in self.expenses['expenses'])
        
        # Total expenses card
        expenses_card = tk.Frame(self.stats_frame, bg=self.colors['primary'], relief=tk.RAISED, bd=1)
        expenses_card.pack(side=tk.LEFT, padx=(0, 15), ipadx=15, ipady=10)
        
        tk.Label(
            expenses_card,
            text=str(total_expenses),
            font=('Segoe UI', 16, 'bold'),
            fg='white',
            bg=self.colors['primary']
        ).pack()
        
        tk.Label(
            expenses_card,
            text="Total Expenses",
            font=('Segoe UI', 9),
            fg='white',
            bg=self.colors['primary']
        ).pack()
        
        # Total amount card
        amount_card = tk.Frame(self.stats_frame, bg=self.colors['success'], relief=tk.RAISED, bd=1)
        amount_card.pack(side=tk.LEFT, ipadx=15, ipady=10)
        
        tk.Label(
            amount_card,
            text=f"₹{total_amount:.2f}",
            font=('Segoe UI', 16, 'bold'),
            fg='white',
            bg=self.colors['success']
        ).pack()
        
        tk.Label(
            amount_card,
            text="Total Amount",
            font=('Segoe UI', 9),
            fg='white',
            bg=self.colors['success']
        ).pack()
    
    def refresh_expense_list(self):
        """Refresh the expense list in the treeview."""
        # Clear existing items
        for item in self.expenses_tree.get_children():
            self.expenses_tree.delete(item)
        
        # Get filter value
        filter_category = self.category_filter.get() if hasattr(self, 'category_filter') else "All"
        
        # Add expenses to treeview
        expenses = self.expenses['expenses']
        if filter_category != "All":
            expenses = [e for e in expenses if e['category'] == filter_category]
        
        # Sort by date (newest first)
        expenses.sort(key=lambda x: x['date'], reverse=True)
        
        for expense in expenses:
            self.expenses_tree.insert(
                "",
                tk.END,
                values=(
                    expense['id'],
                    expense['date'],
                    expense['description'],
                    expense['category'],
                    f"₹{expense['amount']:.2f}"
                )
            )
        
        # Update quick stats
        self.update_quick_stats()
        self.status_label.config(text=f"Showing {len(expenses)} expenses")
    
    def filter_expenses(self, event=None):
        """Filter expenses by category."""
        self.refresh_expense_list()
    
    def add_expense(self):
        """Add a new expense."""
        description = self.desc_entry.get().strip()
        amount_str = self.amount_entry.get().strip()
        category = self.category_combo.get()
        
        # Validation
        if not description:
            messagebox.showerror("Error", "Please enter a description")
            return
        
        if not amount_str:
            messagebox.showerror("Error", "Please enter an amount")
            return
        
        if not category:
            messagebox.showerror("Error", "Please select a category")
            return
        
        try:
            amount = float(amount_str)
            if amount <= 0:
                raise ValueError("Amount must be positive")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive amount")
            return
        
        # Get next ID
        next_id = 1
        if self.expenses['expenses']:
            next_id = max(expense['id'] for expense in self.expenses['expenses']) + 1
        
        # Create expense
        expense = {
            "id": next_id,
            "description": description,
            "amount": round(amount, 2),
            "category": category,
            "date": date.today().isoformat()
        }
        
        # Add to expenses
        self.expenses['expenses'].append(expense)
        self._save_expenses()
        
        # Clear form
        self.desc_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.category_combo.set("")
        
        # Refresh display
        self.refresh_expense_list()
        self.update_summary()
        self.update_budget_status()
        
        # Show success message
        messagebox.showinfo("Success", f"Expense added successfully!\n{description} - ₹{amount:.2f}")
        
        # Check budget warning
        self.check_budget_warning(expense['date'])
    
    def check_budget_warning(self, expense_date):
        """Check if budget is exceeded and show warning."""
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
            messagebox.showwarning(
                "Budget Warning",
                f"You've exceeded your monthly budget by ₹{overage:.2f}!\n\n"
                f"Budget: ₹{budget:.2f}\n"
                f"Spent: ₹{monthly_total:.2f}"
            )
    def edit_selected_expense(self):
        """Edit the selected expense."""
        selection = self.expenses_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an expense to edit")
            return
        
        # Get selected expense
        item = self.expenses_tree.item(selection[0])
        expense_id = int(item['values'][0])
        
        # Find expense in data
        expense = None
        for exp in self.expenses['expenses']:
            if exp['id'] == expense_id:
                expense = exp
                break
        
        if not expense:
            messagebox.showerror("Error", "Expense not found")
            return
        
        # Create edit dialog
        self.create_edit_dialog(expense)
    
    def create_edit_dialog(self, expense):
        """Create edit expense dialog."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Expense")
        dialog.geometry("400x300")
        dialog.configure(bg=self.colors['background'])
        dialog.resizable(False, False)
        
        # Center dialog
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Form frame
        form_frame = tk.Frame(dialog, bg=self.colors['surface'], relief=tk.RAISED, bd=1)
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        tk.Label(
            form_frame,
            text="Edit Expense",
            font=('Segoe UI', 16, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['surface']
        ).pack(pady=(20, 30))
        
        # Description
        tk.Label(
            form_frame,
            text="Description:",
            font=('Segoe UI', 10, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['surface']
        ).pack(anchor=tk.W, padx=20)
        
        desc_entry = ttk.Entry(form_frame, font=('Segoe UI', 10), width=40)
        desc_entry.pack(pady=(5, 15), padx=20)
        desc_entry.insert(0, expense['description'])
        
        # Amount
        tk.Label(
            form_frame,
            text="Amount (₹):",
            font=('Segoe UI', 10, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['surface']
        ).pack(anchor=tk.W, padx=20)
        
        amount_entry = ttk.Entry(form_frame, font=('Segoe UI', 10), width=40)
        amount_entry.pack(pady=(5, 15), padx=20)
        amount_entry.insert(0, str(expense['amount']))
        
        # Category
        tk.Label(
            form_frame,
            text="Category:",
            font=('Segoe UI', 10, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['surface']
        ).pack(anchor=tk.W, padx=20)
        
        category_combo = ttk.Combobox(
            form_frame,
            values=self.categories,
            state="readonly",
            font=('Segoe UI', 10),
            width=37
        )
        category_combo.pack(pady=(5, 20), padx=20)
        category_combo.set(expense['category'])
        
        # Buttons
        button_frame = tk.Frame(form_frame, bg=self.colors['surface'])
        button_frame.pack(pady=20)
        
        def save_changes():
            description = desc_entry.get().strip()
            amount_str = amount_entry.get().strip()
            category = category_combo.get()
            
            if not description or not amount_str or not category:
                messagebox.showerror("Error", "All fields are required")
                return
            
            try:
                amount = float(amount_str)
                if amount <= 0:
                    raise ValueError("Amount must be positive")
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid positive amount")
                return
            
            # Update expense
            expense['description'] = description
            expense['amount'] = round(amount, 2)
            expense['category'] = category
            
            self._save_expenses()
            self.refresh_expense_list()
            self.update_summary()
            self.update_budget_status()
            
            dialog.destroy()
            messagebox.showinfo("Success", "Expense updated successfully!")
        
        ttk.Button(
            button_frame,
            text="💾 Save Changes",
            command=save_changes,
            style="Primary.TButton"
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            button_frame,
            text="❌ Cancel",
            command=dialog.destroy,
            style="Modern.TButton"
        ).pack(side=tk.LEFT)
    
    def delete_selected_expense(self):
        """Delete the selected expense."""
        selection = self.expenses_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an expense to delete")
            return
        
        # Get selected expense
        item = self.expenses_tree.item(selection[0])
        expense_id = int(item['values'][0])
        description = item['values'][2]
        
        # Confirm deletion
        if messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete this expense?\n\n{description}"
        ):
            # Remove expense
            self.expenses['expenses'] = [
                e for e in self.expenses['expenses'] if e['id'] != expense_id
            ]
            self._save_expenses()
            
            # Refresh display
            self.refresh_expense_list()
            self.update_summary()
            self.update_budget_status()
            
            messagebox.showinfo("Success", "Expense deleted successfully!")
    
    def export_expenses(self):
        """Export expenses to CSV file."""
        if not self.expenses['expenses']:
            messagebox.showwarning("Warning", "No expenses to export")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="Export Expenses"
        )
        
        if filename:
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
                
                messagebox.showinfo(
                    "Success",
                    f"Expenses exported successfully!\n\nFile: {filename}\nRecords: {len(self.expenses['expenses'])}"
                )
                
            except IOError as e:
                messagebox.showerror("Error", f"Failed to export expenses: {e}")
    def on_summary_type_change(self, event=None):
        """Handle summary type change."""
        summary_type = self.summary_type.get()
        
        if summary_type == "Custom Month":
            self.month_year_frame.pack(side=tk.LEFT, padx=(10, 0))
        else:
            self.month_year_frame.pack_forget()
        
        self.update_summary()
    
    def update_summary(self):
        """Update the summary display."""
        summary_type = self.summary_type.get()
        
        self.summary_text.config(state=tk.NORMAL)
        self.summary_text.delete(1.0, tk.END)
        
        expenses = self.expenses['expenses']
        
        if summary_type == "This Month":
            current_date = date.today()
            expenses = [
                e for e in expenses
                if datetime.fromisoformat(e['date']).date().month == current_date.month
                and datetime.fromisoformat(e['date']).date().year == current_date.year
            ]
            title = f"Summary for {current_date.strftime('%B %Y')}"
        
        elif summary_type == "Custom Month":
            if self.month_combo.get() and self.year_combo.get():
                month = int(self.month_combo.get().split(' - ')[0])
                year = int(self.year_combo.get())
                expenses = [
                    e for e in expenses
                    if datetime.fromisoformat(e['date']).date().month == month
                    and datetime.fromisoformat(e['date']).date().year == year
                ]
                title = f"Summary for {datetime(year, month, 1).strftime('%B %Y')}"
            else:
                title = "Custom Month Summary"
        
        else:  # All Time
            title = "All Time Summary"
        
        if not expenses:
            self.summary_text.insert(tk.END, f"{title}\n{'='*50}\n\nNo expenses found for this period.")
            self.summary_text.config(state=tk.DISABLED)
            return
        
        total = sum(expense['amount'] for expense in expenses)
        
        # Category breakdown
        category_totals = {}
        for expense in expenses:
            category = expense['category']
            category_totals[category] = category_totals.get(category, 0) + expense['amount']
        
        # Build summary text
        summary = f"{title}\n{'='*50}\n\n"
        summary += f"Total Expenses: ₹{total:.2f}\n"
        summary += f"Number of Expenses: {len(expenses)}\n\n"
        summary += "Breakdown by Category:\n"
        summary += "-" * 30 + "\n"
        
        for category, amount in sorted(category_totals.items()):
            percentage = (amount / total) * 100
            summary += f"{category:<15}: ₹{amount:>8.2f} ({percentage:>5.1f}%)\n"
        
        # Recent expenses
        summary += f"\n\nRecent Expenses:\n"
        summary += "-" * 30 + "\n"
        recent_expenses = sorted(expenses, key=lambda x: x['date'], reverse=True)[:10]
        
        for expense in recent_expenses:
            summary += f"{expense['date']} | {expense['description'][:20]:<20} | "
            summary += f"{expense['category']:<12} | ₹{expense['amount']:>7.2f}\n"
        
        self.summary_text.insert(tk.END, summary)
        self.summary_text.config(state=tk.DISABLED)
    
    def set_budget(self):
        """Set monthly budget."""
        if not self.budget_month.get() or not self.budget_year.get() or not self.budget_amount.get():
            messagebox.showerror("Error", "Please fill in all budget fields")
            return
        
        try:
            month = int(self.budget_month.get().split(' - ')[0])
            year = int(self.budget_year.get())
            amount = float(self.budget_amount.get())
            
            if amount <= 0:
                raise ValueError("Budget amount must be positive")
            
            month_key = f"{year}-{month:02d}"
            self.expenses['budget'][month_key] = round(amount, 2)
            self._save_expenses()
            
            # Clear form
            self.budget_month.set("")
            self.budget_amount.delete(0, tk.END)
            
            # Update display
            self.update_budget_status()
            
            month_name = datetime(year, month, 1).strftime("%B")
            messagebox.showinfo("Success", f"Budget set for {month_name} {year}: ₹{amount:.2f}")
            
        except ValueError as e:
            messagebox.showerror("Error", "Please enter a valid positive amount")
    
    def update_budget_status(self):
        """Update budget status display."""
        self.budget_status_text.config(state=tk.NORMAL)
        self.budget_status_text.delete(1.0, tk.END)
        
        if not self.expenses['budget']:
            self.budget_status_text.insert(tk.END, "No budgets set yet.\n\nUse the form above to set monthly budgets.")
            self.budget_status_text.config(state=tk.DISABLED)
            return
        
        status = "Budget Status Overview\n"
        status += "=" * 50 + "\n\n"
        
        # Sort budgets by date
        sorted_budgets = sorted(self.expenses['budget'].items())
        
        for month_key, budget in sorted_budgets:
            year, month = month_key.split('-')
            month_name = datetime(int(year), int(month), 1).strftime("%B %Y")
            
            # Calculate spent amount for this month
            spent = 0
            for expense in self.expenses['expenses']:
                exp_date = datetime.fromisoformat(expense['date']).date()
                if f"{exp_date.year}-{exp_date.month:02d}" == month_key:
                    spent += expense['amount']
            
            remaining = budget - spent
            percentage = (spent / budget) * 100 if budget > 0 else 0
            
            status += f"{month_name}:\n"
            status += f"  Budget: ₹{budget:.2f}\n"
            status += f"  Spent:  ₹{spent:.2f} ({percentage:.1f}%)\n"
            
            if remaining >= 0:
                status += f"  Status: ₹{remaining:.2f} remaining ✓\n"
            else:
                status += f"  Status: ₹{abs(remaining):.2f} over budget ⚠️\n"
            
            status += "\n"
        
        self.budget_status_text.insert(tk.END, status)
        self.budget_status_text.config(state=tk.DISABLED)
    
    def run(self):
        """Start the GUI application."""
        self.root.mainloop()


def main():
    """Main entry point for the GUI application."""
    try:
        app = ExpenseTrackerGUI()
        app.run()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to start application: {e}")


if __name__ == "__main__":
    main()