# Expense Tracker - Usage Examples

## Quick Start Guide

### 1. Add Your First Expense
```bash
python expense_tracker.py add "Coffee" 45.00 Food
```

### 2. Add More Expenses
```bash
python expense_tracker.py add "Gas" 450.00 Travel
python expense_tracker.py add "Netflix" 199.00 Entertainment
python expense_tracker.py add "Groceries" 678.90 Food
python expense_tracker.py add "Phone bill" 450.00 Bills
```

### 3. View All Expenses
```bash
python expense_tracker.py list
```

### 4. Filter by Category
```bash
python expense_tracker.py list --category Food
```

### 5. Get Summary
```bash
python expense_tracker.py summary
```

### 6. Set Monthly Budget
```bash
python expense_tracker.py budget 12 2024 20000.00
```

### 7. Update an Expense
```bash
python expense_tracker.py update 1 --amount 50.00
python expense_tracker.py update 2 --description "Premium gas"
```

### 8. Delete an Expense
```bash
python expense_tracker.py delete 1
```

### 9. Export to CSV
```bash
python expense_tracker.py export my_expenses.csv
```

### 10. Monthly Summary
```bash
python expense_tracker.py summary --month 12 --year 2024
```

## Available Categories
- Food
- Travel
- Shopping
- Bills
- Entertainment
- Healthcare
- Other

## Error Handling Examples

### Invalid Amount
```bash
python expense_tracker.py add "Test" -50.00 Food
# Error: Amount must be positive
```

### Invalid Category
```bash
python expense_tracker.py add "Test" 50.00 InvalidCategory
# Error: Invalid category. Choose from: Food, Travel, Shopping, Bills, Entertainment, Healthcare, Other
```

### Non-existent ID
```bash
python expense_tracker.py update 999 --amount 100.00
# Error: Expense with ID 999 not found
```

## Sample Output

### Adding Expense
```
$ python expense_tracker.py add "Lunch" 125.00 Food
[SUCCESS] Expense added successfully (ID: 1)
  Lunch - ₹125.00 (Food)
```

### Listing Expenses
```
$ python expense_tracker.py list

[EXPENSES] All Expenses:
ID   Date         Description               Category        Amount
----------------------------------------------------------------------
3    2024-12-23   Phone bill                Bills           ₹450.00
2    2024-12-23   Gas                       Travel          ₹450.00
1    2024-12-23   Lunch                     Food            ₹125.00
```

### Summary Report
```
$ python expense_tracker.py summary

[SUMMARY] Expense Summary:
Total Expenses: ₹1025.00
Number of Expenses: 3

[BREAKDOWN] By Category:
  Bills          :   ₹450.00 ( 43.9%)
  Travel         :   ₹450.00 ( 43.9%)
  Food           :   ₹125.00 ( 12.2%)
```

### Budget Warning
```
$ python expense_tracker.py add "Expensive dinner" 1500.00 Food
[SUCCESS] Expense added successfully (ID: 4)
  Expensive dinner - ₹1500.00 (Food)
[WARNING] Budget Alert: You've exceeded your monthly budget by ₹255.00
```