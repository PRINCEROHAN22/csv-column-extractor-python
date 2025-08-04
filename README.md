# CSV Column Extractor

This is a simple Python automation tool that extracts specific columns from a CSV file and creates a clean summary file.

## 💡 Features
- Reads any CSV file using Python's built-in `csv` module
- Extracts user-defined columns (Name, Email in this case)
- Saves output as `summary.csv`

## 📁 Sample Input
    Name,Email,Age,City
    Alice,alice@example.com,25,New York
    Bob,bob@example.com,30,Los Angeles
    Charlie,charlie@example.com,22,Chicago


## ✅ Output
    Name,Email
    Alice,alice@example.com
    Bob,bob@example.com
    Charlie,charlie@example.com


## 🚀 How to Run
```bash
python extract_columns.py
