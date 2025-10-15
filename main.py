from user import register, login
from admin import add_question, view_questions
from quiz import take_quiz
from results import view_results
from db_connection import get_connection

def register_admin():
    """Create an admin account"""
    con = get_connection()
    cur = con.cursor()
    username = input("Enter admin username: ")
    password = input("Enter admin password: ")
    try:
        cur.execute("INSERT INTO users (username, password, is_admin) VALUES (%s, %s, %s)", (username, password, 1))
        con.commit()
        print("✅ Admin registration successful!")
    except:
        print("⚠️ Username already exists.")
    finally:
        con.close()

def main():
    while True:
        print("\n===== Welcome to QUIZ GAME =====")
        print("1. Register as User")
        print("2. Register as Admin")
        print("3. Login")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            register_admin()
        elif choice == "3":
            user = login()
            if user:
                if user["is_admin"]:
                    while True:
                        print("\n--- Admin Menu ---")
                        print("1. Add Question")
                        print("2. View Questions")
                        print("3. Logout")
                        ch = input("Enter choice: ")
                        if ch == "1":
                            add_question()
                        elif ch == "2":
                            view_questions()
                        elif ch == "3":
                            break
                        else:
                            print("Invalid choice.")
                else:
                    while True:
                        print("\n--- User Menu ---")
                        print("1. Take Quiz")
                        print("2. View Results")
                        print("3. Logout")
                        ch = input("Enter choice: ")
                        if ch == "1":
                            take_quiz(user)
                        elif ch == "2":
                            view_results(user)
                        elif ch == "3":
                            break
                        else:
                            print("Invalid choice.")
        elif choice == "4":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()

