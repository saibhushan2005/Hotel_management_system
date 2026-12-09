# 🏨 Hotel Management System

A simple and efficient **Hotel Management System** developed using Python, FastAPI, SQLite, SQLAlchemy, HTML, CSS, and Jinja2.

This project helps manage hotel operations, including room management, customer management, and booking management through a user-friendly web interface.

## 🚀 Features

### 1. Room Management
- Add new rooms.
- View all available rooms.
- Edit room details.
- Delete rooms.
- Manage room types and prices.
- Track room availability status.

### 2. Customer Management
- Add new customers.
- View customer details.
- Update customer information.
- Delete customer records.

### 3. Booking Management
- Create new bookings.
- Select customers and available rooms.
- Manage check-in and check-out dates.
- Automatically calculate total booking amount based on the number of nights.
- Update booking details.
- Track booking status.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API and web framework |
| SQLite | Database |
| SQLAlchemy | ORM and database operations |
| HTML | Frontend structure |
| CSS | Frontend styling |
| Jinja2 | Template rendering |

## 📂 Project Structure

```text
hotel_management/
│
├── main.py
├── database.py
├── models.py
├── hotel.db
│
├── templates/
│   ├── home.html
│   ├── rooms.html
│   ├── room_add.html
│   ├── edit.html
│   ├── customers.html
│   ├── customer_edit.html
│   ├── bookings.html
│   └── booking_edit.html
│
├── static/
│   └── style.css
│
├── venv/
│
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/saibhushan2005/Hotel_management_system.git
```

### Step 2: Navigate to the project folder

```bash
cd Hotel_management_system
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy jinja2 python-multipart
```

### Step 6: Run the application

```bash
uvicorn main:app --reload
```

### Step 7: Open in browser

```text
http://127.0.0.1:8000
```

## 💡 Key Learning Outcomes

- Developed web applications using FastAPI.
- Implemented CRUD operations.
- Learned SQLAlchemy ORM concepts.
- Integrated SQLite database with Python.
- Used Jinja2 for dynamic HTML rendering.
- Implemented room and booking management logic.
- Practiced backend and frontend integration.

## 👨‍💻 Author

**Pilla Sai Bhushan**

B.Tech – Information Technology (2026)

GitHub: https://github.com/saibhushan2005

---

⭐ If you find this project useful, feel free to explore the repository and give it a star!