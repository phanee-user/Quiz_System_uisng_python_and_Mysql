# 🧠 Quiz System Project

The **Quiz System** is a **Python-based console application** developed using **MySQL** as the database.  
It allows **users** to register, log in, take quizzes, and view their scores, while an **admin** can manage quiz questions and monitor user performance.

This project demonstrates fundamental concepts of **Python programming**, **database connectivity**, and **modular code design** — making it an excellent example for beginners and a strong addition to a fresher’s GitHub portfolio.

---

## 🎯 Project Overview

The Quiz System is designed to make quiz management simple and effective.  
It includes two major roles:

1. **Admin:**
   - Can add, update, or view quiz questions.
   - Can view all users and their results.
   - Has full control over the quiz database.

2. **User:**
   - Can register and log in.
   - Can take quizzes.
   - Receives instant feedback with score and percentage.

This system is a good example of how **Python interacts with databases** to create real-time applications.

---

## 🛠️ Technologies Used
| Technology | Purpose |
|-------------|----------|
| **Python 3.x** | Core programming language |
| **MySQL** | Database to store user info, questions, and results |
| **mysql-connector-python** | To connect Python with MySQL |
| **VS Code** | Development environment |

---

## 📂 Project Structure
```
Quiz_system_project/
│
├── main.py              # Entry point; handles navigation (Admin/User)
├── admin.py             # Manages admin features like adding questions
├── quiz.py              # Quiz logic, scoring, and question display
├── results.py           # Stores and displays quiz results
├── user.py              # Handles user registration and login
├── db_connection.py     # Establishes MySQL database connection
└── __pycache__/         # Auto-generated cache files (ignore)
```

---

## 🧩 How It Works (Detailed Explanation)

1. **Database Connection (`db_connection.py`):**
   - Connects the project to the MySQL database.
   - Ensures smooth data transfer between Python and MySQL.

2. **User Module (`user.py`):**
   - Allows new users to register and existing users to log in.
   - Stores login credentials securely in the database.

3. **Admin Module (`admin.py`):**
   - Provides special privileges for the admin to add new questions.
   - Admin can view users and their results.
   - Helps maintain control over the system.

4. **Quiz Logic (`quiz.py`):**
   - Fetches questions from the database.
   - Displays them to the user one by one.
   - Calculates total score and percentage based on correct answers.

5. **Results Module (`results.py`):**
   - Stores quiz scores, total questions, and percentages.
   - Displays results in a clean, user-friendly format.

6. **Main Program (`main.py`):**
   - Acts as the entry point.
   - Shows the initial menu for user/admin login.
   - Routes the user to appropriate modules.

---

## 🧱 Database Setup (MySQL)
1. Open MySQL and create a database:
   ```sql
   CREATE DATABASE quiz_system;
   ```
2. Update credentials in `db_connection.py`:
   ```python
   con = mysql.connector.connect(
       host="localhost",
       user="root",
       password="your_password",
       database="quiz_system"
   )
   ```
3. Create the necessary tables (example):
   ```sql
   CREATE TABLE users (
       id INT AUTO_INCREMENT PRIMARY KEY,
       username VARCHAR(100) UNIQUE,
       password VARCHAR(100)
   );

   CREATE TABLE questions (
       id INT AUTO_INCREMENT PRIMARY KEY,
       question TEXT,
       option1 VARCHAR(100),
       option2 VARCHAR(100),
       option3 VARCHAR(100),
       option4 VARCHAR(100),
       correct_option INT
   );

   CREATE TABLE results (
       id INT AUTO_INCREMENT PRIMARY KEY,
       user_id INT,
       score INT,
       total INT,
       percentage FLOAT,
       date_taken DATETIME DEFAULT CURRENT_TIMESTAMP,
       FOREIGN KEY (user_id) REFERENCES users(id)
   );
   ```

---

## 🧑‍💻 How to Run the Project

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/Quiz_system_project.git
   ```

2. Open the folder in VS Code:
   ```bash
   cd Quiz_system_project
   ```

3. Install MySQL connector (if not installed):
   ```bash
   pip install mysql-connector-python
   ```

4. Run the application:
   ```bash
   python main.py
   ```

---

## 🚀 Features Summary

✅ User Registration and Login  
✅ Admin Management Panel  
✅ Add, Edit, and Delete Quiz Questions  
✅ Real-time Score and Percentage Calculation  
✅ Result History Stored in Database  
✅ Console-Based Interface (Simple and Fast)

---

## 💡 Future Enhancements
- Add GUI using **Tkinter** or **Django**
- Add **timer** for each quiz question
- Email score report to users after completion
- Create an **online version** with Django + React

---

## 🧱 .gitignore (Recommended)
To keep your repository clean:
```
__pycache__/
*.pyc
.env
```

---

## 👨‍🎓 Developed By
**Amudalapalli Phaneendra**  
🎓 MCA Student — Acharya Nagarjuna University  
📧 [phanee.user@gmail.com](mailto:phanee.user@gmail.com)

---

⭐ *If you like this project, please give it a star on GitHub to support my learning journey!*
