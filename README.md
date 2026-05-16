## Technologies Used
- Python
- Django
- SQLite
- HTML/CSS
- Bootstrap

# BizFlow — Business Management System

Full-stack Django project with:
- User Authentication (login, register, logout)
- Dashboard with KPI cards
- Customer Management (list, add, edit, delete)
- Product Management (list, add, edit, delete)
- Invoice System with dynamic line items (formset)
- Expense Tracking
- Business Reports
- Team / User Management

---

## ▶ Quick Start (Windows)

```
Double-click setup_windows.bat
```
Then when setup finishes:
```
venv\Scripts\activate
python manage.py runserver
```

## ▶ Quick Start (Mac / Linux)

```bash
chmod +x setup_mac_linux.sh
./setup_mac_linux.sh
source venv/bin/activate
python manage.py runserver
```

## ▶ Manual Setup (any OS)

```bash
# 1. Create & activate virtual environment
python -m venv venv
source venv/bin/activate          # Mac/Linux
venv\Scripts\activate             # Windows

# 2. Install Django
pip install -r requirements.txt

# 3. Create database
python manage.py makemigrations
python manage.py migrate

# 4. Create admin account
python manage.py createsuperuser

# 5. Run
python manage.py runserver
```

---

## Pages

| URL | Page |
|-----|------|
| http://127.0.0.1:8000/ | Login |
| http://127.0.0.1:8000/dashboard/ | Dashboard |
| http://127.0.0.1:8000/customers/ | Customers |
| http://127.0.0.1:8000/products/ | Products |
| http://127.0.0.1:8000/invoices/ | Invoices |
| http://127.0.0.1:8000/expenses/ | Expenses |
| http://127.0.0.1:8000/reports/ | Reports |
| http://127.0.0.1:8000/team/ | Team |
| http://127.0.0.1:8000/admin/ | Django Admin |
