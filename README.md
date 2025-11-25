# PYPROJ – User Registration & Login System (Python)

A simple Python-based command-line project that demonstrates how real applications manage **user registration, login, logout, and dashboard navigation**.

This mini-project is perfect for beginners who want to understand the logic behind authentication systems used in websites and software applications.

##  Features

- Register new users  
- Email duplication check  
- Login with email & password  
- Dashboard simulation  
- Logout functionality  
- Simple and clean code structure  

---

##  Project File
registerusers.py

This file contains all logic for:

- `register()`
- `login()`
- `dashboard()`
- `logout()`
- Main application loop

---

## Technologies Used

- **Python 3.x**
- Basic data structures (list, dictionary)
- CLI (Command Line Interface)

---

##  How to Run the Project

1. Install Python (if not already installed)  
2. Open terminal / command prompt  
3. Navigate to the folder containing `registerusers.py`  
4. Run: python registerusers.py

---

##  Flow of the Application
MAIN MENU
│
├── Register ➝ Store user ➝ Back to menu
├── Login ➝ Dashboard ➝ Logout
└── Exit Program

---

##  Example Output
===== MAIN MENU =====
1. Register
2. Login
3. Logout
4. Exit
Enter your choice: 1

--- User Registration ---
Enter name: madhu
Enter email: madhu@gmail.com
Enter password: [hidden]
Confirm password: [hidden]
Registration successful!

===== MAIN MENU =====
1. Register
2. Login
3. Logout
4. Exit
Enter your choice: 2

--- User Login ---
Enter email: madhu@gmail.com
Enter password: [hidden]
Login successful!

--- Dashboard ---
Welcome, madhu!
1. Logout
2. Exit
Enter your choice: 1
Logged out successfully!






