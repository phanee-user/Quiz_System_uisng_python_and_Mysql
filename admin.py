from db_connection import get_connection

def add_question():
    con = get_connection()
    cur = con.cursor()
    question = input("Enter question: ")
    option1 = input("Option 1: ")
    option2 = input("Option 2: ")
    option3 = input("Option 3: ")
    option4 = input("Option 4: ")
    correct_option = int(input("Enter correct option number (1-4): "))

    cur.execute(
        "INSERT INTO questions (question, option1, option2, option3, option4, correct_option) VALUES (%s, %s, %s, %s, %s, %s)",
        (question, option1, option2, option3, option4, correct_option)
    )
    con.commit()
    con.close()
    print("✅ Question added successfully!")

def view_questions():
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM questions")
    questions = cur.fetchall()
    con.close()

    print("\n📋 All Questions:")
    for q in questions:
        print(f"{q[0]}. {q[1]}  (Answer: {q[6]})")
