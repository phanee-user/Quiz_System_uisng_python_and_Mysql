import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="phanee@5249",
        database="quiz_system_project"
    )
