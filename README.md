# Budget Manager (Django Web Application)

A personal finance and expense tracking web application built with Python and Django.

## Features
- **User Authentication:** Secure Signup, Password Login, and Logout functionality.
- **Email OTP Login:** Passwordless login using a 6-digit OTP verification system via Django sessions.
- **Income & Expense Tracking:** Add, categorize (Salary, Food, Travel, Bills, Shopping), and delete transactions.
- **Real-time Summary:** Automatically calculates Total Balance, Total Income, and Total Expense per user.

## Tech Stack
- **Backend:** Python, Django
- **Frontend:** HTML, CSS (Static Files)
- **Database:** SQLite

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd budget-manager
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   uv venv
   .venv\Scripts\activate
   uv pip install -r requirements.txt
   ```
3. Run migrations and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
