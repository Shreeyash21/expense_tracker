# Installation & Setup Guide

## 📋 System Requirements

### Minimum Requirements
- **Python**: 3.6 or higher
- **Operating System**: Windows 10+, macOS 10.12+, or Linux (any modern distribution)
- **Memory**: 50MB free RAM
- **Storage**: 10MB free disk space
- **Display**: 1024x768 resolution (for GUI)

### Recommended Requirements
- **Python**: 3.8 or higher
- **Memory**: 100MB free RAM
- **Storage**: 50MB free disk space (for data files)
- **Display**: 1200x800 resolution or higher (for optimal GUI experience)

## 🚀 Quick Start

### 1. Download Files
Download all the following files to a folder on your computer:

**Core Files:**
- `expense_tracker.py` - Command-line version
- `expense_tracker_gui.py` - GUI version
- `launch_gui.py` - GUI launcher

**Documentation:**
- `README.md` - Main documentation
- `GUI_README.md` - GUI-specific guide
- `USAGE_EXAMPLES.md` - Usage examples
- `FEATURE_COMPARISON.md` - CLI vs GUI comparison

### 2. Verify Python Installation
Open a terminal/command prompt and check Python version:

**Windows:**
```cmd
python --version
```

**macOS/Linux:**
```bash
python3 --version
```

If Python is not installed, download it from [python.org](https://python.org).

### 3. Test Installation
Navigate to your project folder and test both versions:

**Test CLI Version:**
```bash
python expense_tracker.py --help
```

**Test GUI Version:**
```bash
python expense_tracker_gui.py
```

## 🖥️ Platform-Specific Setup

### Windows Setup

#### Option 1: Using Command Prompt
1. Open Command Prompt (cmd)
2. Navigate to your project folder:
   ```cmd
   cd "C:\path\to\your\expense-tracker"
   ```
3. Run the application:
   ```cmd
   python expense_tracker.py --help
   python expense_tracker_gui.py
   ```

#### Option 2: Using PowerShell
1. Open PowerShell
2. Navigate to your project folder:
   ```powershell
   cd "C:\path\to\your\expense-tracker"
   ```
3. Run the application:
   ```powershell
   python expense_tracker.py --help
   python expense_tracker_gui.py
   ```

#### Option 3: Double-Click (GUI Only)
1. Right-click on `expense_tracker_gui.py`
2. Select "Open with" → "Python"
3. The GUI will launch automatically

### macOS Setup

#### Using Terminal
1. Open Terminal (Applications → Utilities → Terminal)
2. Navigate to your project folder:
   ```bash
   cd /path/to/your/expense-tracker
   ```
3. Run the application:
   ```bash
   python3 expense_tracker.py --help
   python3 expense_tracker_gui.py
   ```

#### Using Finder (GUI Only)
1. Double-click on `expense_tracker_gui.py`
2. If prompted, select Python as the default application

### Linux Setup

#### Using Terminal
1. Open your terminal application
2. Navigate to your project folder:
   ```bash
   cd /path/to/your/expense-tracker
   ```
3. Make files executable (optional):
   ```bash
   chmod +x expense_tracker.py
   chmod +x expense_tracker_gui.py
   ```
4. Run the application:
   ```bash
   python3 expense_tracker.py --help
   python3 expense_tracker_gui.py
   ```

## 🔧 Configuration

### Data Storage Location
By default, the application creates an `expenses.json` file in the same directory as the script. This file contains:
- All expense records
- Budget settings
- Application configuration

### Customizing Data Location
To use a different data file location, you can modify the `data_file` parameter in the code or create a symbolic link.

### Backup Recommendations
1. **Regular Backups**: Copy `expenses.json` to a backup location regularly
2. **Cloud Storage**: Place the project folder in Dropbox, Google Drive, or OneDrive
3. **Version Control**: Use Git to track changes (exclude sensitive data)

## 🎨 GUI Theme Customization

The GUI uses a modern light theme by default. To customize colors, modify the `colors` dictionary in `expense_tracker_gui.py`:

```python
self.colors = {
    'primary': '#2563eb',      # Blue - Change to your preferred primary color
    'success': '#10b981',      # Green - Success messages and positive actions
    'warning': '#f59e0b',      # Amber - Warnings and edit actions
    'danger': '#ef4444',       # Red - Delete actions and errors
    'background': '#ffffff',   # White - Main background
    'surface': '#f8fafc',      # Light gray - Cards and surfaces
    # ... other colors
}
```

## 🚨 Troubleshooting

### Common Issues

#### "Python is not recognized" (Windows)
**Problem**: Python not in system PATH
**Solution**: 
1. Reinstall Python with "Add to PATH" option checked
2. Or manually add Python to PATH in System Environment Variables

#### "No module named tkinter" (Linux)
**Problem**: tkinter not installed
**Solution**:
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# CentOS/RHEL
sudo yum install tkinter

# Fedora
sudo dnf install python3-tkinter
```

#### GUI doesn't start
**Problem**: Display issues or missing dependencies
**Solutions**:
1. Check if you're using SSH without X11 forwarding
2. Verify tkinter installation: `python -c "import tkinter"`
3. Try the CLI version first to test basic functionality

#### Permission denied errors
**Problem**: Cannot write to data file
**Solutions**:
1. Check folder permissions
2. Run from a folder where you have write access
3. On Linux/macOS: `chmod 755 .` in the project directory

#### Data file corruption
**Problem**: JSON file becomes corrupted
**Solutions**:
1. Delete `expenses.json` to start fresh
2. Restore from backup
3. Manually fix JSON syntax errors

### Getting Help

#### Check Application Status
Both versions provide helpful error messages:

**CLI Version:**
```bash
python expense_tracker.py --help
```

**GUI Version:**
- Error dialogs show detailed information
- Check console output for additional details

#### Verify Installation
Test basic Python functionality:
```python
python -c "import json, csv, datetime, os; print('All modules available')"
```

#### Test Data Operations
Create a test expense to verify everything works:
```bash
python expense_tracker.py add "Test" 1.00 Other
python expense_tracker.py list
python expense_tracker.py delete 1
```

## 📱 Usage Recommendations

### For New Users
1. Start with the GUI version for easier learning
2. Add a few test expenses to understand the interface
3. Explore all tabs to see available features
4. Set up a monthly budget to see warnings in action
5. Try exporting data to CSV

### For Power Users
1. Learn the CLI commands for quick data entry
2. Create shell aliases for common operations
3. Use the GUI for data analysis and visualization
4. Set up automated backups of the JSON file
5. Consider integrating with other tools via CSV export

### For Teams
1. Store the project folder in shared cloud storage
2. Use the GUI for demonstrations and training
3. Establish consistent category naming conventions
4. Set up regular data export schedules
5. Create usage guidelines for your organization

## 🎯 Next Steps

After installation:

1. **Read the Documentation**: Review README.md and GUI_README.md
2. **Try Examples**: Follow USAGE_EXAMPLES.md for hands-on learning
3. **Compare Versions**: Read FEATURE_COMPARISON.md to understand differences
4. **Start Tracking**: Begin entering your real expense data
5. **Set Budgets**: Establish monthly spending limits
6. **Regular Reviews**: Use summary features to analyze spending patterns

## 🔄 Updates and Maintenance

### Keeping Data Safe
- Regularly backup your `expenses.json` file
- Test backups by copying to a new location and running the application
- Consider using version control for change tracking

### Performance Tips
- The application handles thousands of expenses efficiently
- For very large datasets (10,000+ expenses), consider periodic archiving
- Use category filters to focus on relevant data

### Future Enhancements
The application is designed to be easily extensible. Common modifications include:
- Adding new expense categories
- Customizing the GUI theme
- Adding new summary report types
- Integrating with external APIs or databases

This installation guide should get you up and running quickly with both versions of the Expense Tracker!