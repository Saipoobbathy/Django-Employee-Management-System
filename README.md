# Employee Management System (Django Web Application)

A clean, beginner-friendly **Employee Management System** built with **Python**, **Django**, **SQLite**, and **Bootstrap 5**. This application demonstrates full **CRUD (Create, Read, Update, Delete)** operations using Django Function-Based Views (FBVs) and ModelForms.

---

## 🌟 Key Features

- ➕ **Create**: Add new employee records with full field validations.
- 📋 **Read**: Display all employees in a responsive Bootstrap 5 table with serial numbers and formatted fields.
- ✏️ **Update**: Edit existing employee details with pre-filled form fields.
- 🗑️ **Delete**: Safe record deletion with a confirmation dialog.
- 🔔 **Flash Messages**: Bootstrap alert notifications for successful Create, Update, and Delete operations.
- 🎨 **Responsive UI**: Built with Bootstrap 5 navbar, cards, forms, tables, and badges.
- 🔒 **Admin Portal**: Fully configured Django Admin interface.

---

## 🛠️ Technology Stack

- **Backend**: Python, Django
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, Bootstrap 5, Bootstrap Icons
- **Architecture**: Function-Based Views (FBVs), Django Templates, ModelForms

---

## 🚀 How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/Saipoobbathy/employee-management-system.git
cd employee-management-system
```

### 2. Create and Activate Virtual Environment
```cmd
python -m venv env
env\Scripts\activate
```

### 3. Install Dependencies
```cmd
pip install django
```

### 4. Apply Database Migrations
```cmd
python manage.py makemigrations
python manage.py migrate
```

### 5. Start Development Server
```cmd
python manage.py runserver
```

Open browser at: `http://127.0.0.1:8000/`

---

## 📁 Project Structure

```text
employee_management/
│
├── manage.py
├── .gitignore
├── README.md
│
├── employee_management/      # Project settings & root routing
│   ├── settings.py
│   └── urls.py
│
└── employees/                # Employee app
    ├── models.py             # Employee database schema
    ├── forms.py              # ModelForm & validations
    ├── views.py              # CRUD function-based views
    ├── urls.py               # Application routing
    ├── admin.py              # Django admin configuration
    └── templates/            # HTML templates with Bootstrap 5
```

---

## 📄 License
This project is open source and available under the [MIT License](LICENSE).
