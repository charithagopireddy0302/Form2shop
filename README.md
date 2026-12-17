# Farm2Home – Fresh from Farm to Family

A full-stack agricultural e-commerce platform built with **Python Flask**, **SQLAlchemy (SQLite / PostgreSQL-ready)**, **HTML**, **CSS**, and **JavaScript**.

## Key Features

- **Multilingual UI:** Switch seamlessly between **English**, **తెలుగు (Telugu)**, and **हिन्दी (Hindi)**.
- **Smart Cart & Checkout:** Instamart-style **`ADD` → `- 1 +`** quantity steppers with a dedicated `/cart` page, itemized bill summary, and order placement.
- **Nutrient & Produce Categories:** Browse Vegetables, Fruits, Dry Fruits, Carbohydrates, Vitamins, Minerals, Fibre, and Protein with real produce photography.
- **Role-Based Auth & Dashboards:** Separate **Customer**, **Farmer**, and **Admin** login/registration flows.
- **Farmer–Customer Chatbox:** Direct messaging between buyers and farmers.

## Project Structure

```text
Form2shop/
├── app.py              # Flask entry point
├── config.py           # App & database configuration
├── setup_images.py     # Fetches realistic product/category images
├── .env.example        # Sample environment variables
├── requirements.txt    # Python dependencies
├── database/           # DB initialization & seeding
├── models/             # SQLAlchemy models
├── routes/             # Page & API routes
├── services/           # Business logic
├── templates/          # HTML templates
├── static/             # CSS, JS, and images
├── tools/              # Utility scripts
└── tests/              # Automated pytest suite
```

## Setup & Run (VS Code Terminal)

```powershell
# 1. Install dependencies
python -m pip install -r requirements.txt

# 2. (Optional) Copy sample environment file if customizing settings
copy .env.example .env

# 3. (Optional) Re-fetch product images if needed
python setup_images.py

# 4. Run the application (initializes & seeds SQLite database automatically)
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
