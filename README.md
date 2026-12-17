# Farm2Home – Fresh from Farm to Family

A full-stack agricultural e-commerce platform built with **Python Flask**, **SQLAlchemy (SQLite / PostgreSQL-ready)**, **HTML**, **CSS**, and **JavaScript**.

## Setup & Run (VS Code Terminal)

```powershell
# 1. Install dependencies
python -m pip install -r requirements.txt

# 2. Run the application (initializes & seeds SQLite database automatically)
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

## Default Test Accounts

- **Admin:** `admin@farm2home.in` / `Admin@123`
- **Customer:** `customer@farm2home.in` / `Customer@123`
- **Farmer:** `rameshwar@farm2home.in` / `Farmer@123`

## Running Tests

```powershell
python -m pytest -v
```
