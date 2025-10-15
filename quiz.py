'''from db_connection import get_connection
from results import save_result
if total == 0:
    print("⚠️ No questions available! Please contact the admin.")
    

def take_quiz(user):
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM questions")
    questions = cur.fetchall()
    con.close()

    score = 0
    total = len(questions)

    for q in questions:
        print(f"\n{q[0]}. {q[1]}")
        print(f"1. {q[2]}")
        print(f"2. {q[3]}")
        print(f"3. {q[4]}")
        print(f"4. {q[5]}")
        ans = int(input("Enter your answer (1-4): "))

        if ans == q[6]:
            score += 1
            print("✅ Correct!")
        else:
            print("❌ Wrong!")

    percentage = (score / total) * 100
    print(f"\n🎯 You scored {score}/{total} ({percentage:.2f}%)")
    save_result(user["id"], score, total, percentage)'''
from db_connection import get_connection
from results import save_result

def take_quiz(user):
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM questions")
    questions = cur.fetchall()
    con.close()

    total = len(questions)
    if total == 0:
        print("⚠️ No questions available! Please contact the admin.")
        return  # ✅ This return is now correctly inside the function

    score = 0

    for q in questions:
        print(f"\n{q[0]}. {q[1]}")
        print(f"1. {q[2]}")
        print(f"2. {q[3]}")
        print(f"3. {q[4]}")
        print(f"4. {q[5]}")
        try:
            ans = int(input("Enter your answer (1-4): "))
            if ans == q[6]:
                score += 1
                print("✅ Correct!")
            else:
                print("❌ Wrong!")
        except ValueError:
            print("⚠️ Invalid input, moving to next question.")

    percentage = (score / total) * 100
    print(f"\n🎯 You scored {score}/{total} ({percentage:.2f}%)")

    save_result(user["id"], score, total, percentage)

