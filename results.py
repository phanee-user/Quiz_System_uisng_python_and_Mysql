from db_connection import get_connection

def save_result(user_id, score, total, percentage):
    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO results (user_id, score, total, percentage) VALUES (%s, %s, %s, %s)",
        (user_id, score, total, percentage)
    )
    con.commit()
    con.close()

def view_results(user):
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT score, total, percentage, date_taken FROM results WHERE user_id=%s", (user["id"],))
    results = cur.fetchall()
    con.close()

    print("\n📜 Your Quiz History:")
    for r in results:
        print(f"Score: {r[0]}/{r[1]} | Percentage: {r[2]:.2f}% | Date: {r[3]}")

