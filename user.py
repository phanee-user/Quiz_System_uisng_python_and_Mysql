from db_connection import get_connection

def register():
    con = get_connection()
    cur = con.cursor()
    username = input("Enter username: ")
    password = input("Enter password: ")
    try:
        cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        con.commit()
        print("✅ Registration successful!")
    except:
        print("⚠️ Username already exists.")
    finally:
        con.close()

def login():
    con = get_connection()
    cur = con.cursor()
    username = input("Enter username: ")
    password = input("Enter password: ")
    cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    user = cur.fetchone()
    con.close()

    if user:
        print(f"✅ Welcome {username}!")
        return {"id": user[0], "username": user[1], "is_admin": user[3]}
    else:
        print("❌ Invalid credentials.")
        return None
