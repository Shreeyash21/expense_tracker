# Command Line Expense Tracker

A professional, feature-rich expense management application that runs entirely from the terminal. Built with Python for efficient personal finance tracking.

**Developed by CYBERVEX - © 2025 All rights reserved.**

## Features

### Core Functionality
- ✅ Add expenses with description, amount, category, and automatic date
- ✅ Update existing expenses using unique IDs
- ✅ Delete expenses by ID
- ✅ View all expenses in a clean, readable format
- ✅ Generate comprehensive expense summaries
- ✅ Monthly expense summaries for any month/year

### Advanced Features
- 📊 **Category Management**: Predefined categories (Food, Travel, Shopping, Bills, Entertainment, Healthcare, Other)
- 💰 **Budget Tracking**: Set monthly budgets with automatic overage warnings
- 📁 **CSV Export**: Export all expenses to CSV for external analysis
- 🔍 **Category Filtering**: Filter expenses by specific categories
- 💾 **Data Persistence**: All data stored locally in JSON format

## Installation

1. Ensure Python 3.6+ is installed on your system
2. Download the `expense_tracker.py` file
3. Make it executable (optional):
   ```bash
   chmod +x expense_tracker.py
   ```

## Usage

### Basic Commands

#### Add an Expense
```bash
python expense_tracker.py add "Lunch at restaurant" 250.50 Food
python expense_tracker.py add "Gas for car" 450.00 Travel
python expense_tracker.py add "Monthly internet" 799.99 Bills
```

#### List All Expenses
```bash
python expense_tracker.py list
```

#### List Expenses by Category
```bash
python expense_tracker.py list --category Food
python expense_tracker.py list --category Travel
```

#### Update an Expense
```bash
# Update amount only
python expense_tracker.py update 1 --amount 300.00

# Update description and category
python expense_tracker.py update 1 --description "Dinner at restaurant" --category Food

# Update all fields
python expense_tracker.py update 1 --description "New description" --amount 500.00 --category Shopping
```

#### Delete an Expense
```bash
python expense_tracker.py delete 1
```

### Summary and Analysis

#### View Total Summary
```bash
python expense_tracker.py summary
```

#### View Monthly Summary
```bash
# Current year
python expense_tracker.py summary --month 3

# Specific year
python expense_tracker.py summary --month 3 --year 2024
```

### Budget Management

#### Set Monthly Budget
```bash
python expense_tracker.py budget 3 2024 5000.00
```

### Data Export

#### Export to CSV
```bash
# Auto-generated filename
python expense_tracker.py export

# Custom filename
python expense_tracker.py export my_expenses.csv
```

## Example Output

### Adding an Expense
```
$ python expense_tracker.py add "Coffee and pastry" 87.50 Food
[SUCCESS] Expense added successfully (ID: 1)
  Coffee and pastry - ₹87.50 (Food)
```

### Listing Expenses
```
$ python expense_tracker.py list

[EXPENSES] All Expenses:
ID   Date         Description              Category        Amount    
----------------------------------------------------------------------
3    2024-03-15   Monthly internet         Bills           ₹799.99   
2    2024-03-15   Gas for car             Travel          ₹450.00   
1    2024-03-15   Coffee and pastry       Food            ₹87.50    
```

### Summary Report
```
$ python expense_tracker.py summary

[SUMMARY] Expense Summary:
Total Expenses: ₹1337.49
Number of Expenses: 3

[BREAKDOWN] By Category:
  Bills          :   ₹799.99 ( 59.8%)
  Travel         :   ₹450.00 ( 33.7%)
  Food           :    ₹87.50 (  6.5%)
```

### Budget Warning
```
$ python expense_tracker.py add "Expensive dinner" 1500.00 Food
[SUCCESS] Expense added successfully (ID: 4)
  Expensive dinner - ₹1500.00 (Food)
[WARNING] Budget Alert: You've exceeded your monthly budget by ₹255.50
```

## Available Categories

- Food
- Travel
- Shopping
- Bills
- Entertainment
- Healthcare
- Other

## Data Storage

All data is stored locally in `expenses.json` in the same directory as the script. The file structure includes:
- Expense records with unique IDs
- Monthly budget settings
- Automatic backup on each operation

## Error Handling

The application includes robust error handling for:
- Invalid amounts (negative or non-numeric)
- Invalid categories
- Non-existent expense IDs
- Invalid date ranges
- File I/O errors
- Malformed JSON data

## Technical Details

- **Language**: Python 3.6+
- **Dependencies**: Standard library only (argparse, json, csv, datetime, os, sys)
- **Data Format**: JSON for persistence
- **Export Format**: CSV with UTF-8 encoding
- **Architecture**: Object-oriented design with modular functions

## Contributing

This project demonstrates professional software engineering practices:
- Clean, maintainable code structure
- Comprehensive error handling
- Type hints for better code documentation
- Modular design for easy extension
- Professional CLI interface with argparse

## License

This project is designed as a portfolio piece demonstrating professional Python development skills.

**© 2025 CYBERVEX. All rights reserved.**