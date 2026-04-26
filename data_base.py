import sqlite3

def create_table():
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        department TEXT,
        symptoms TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_data(department, symptoms):
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients (department, symptoms)
    VALUES (?, ?)
    """, (department, symptoms))

    conn.commit()
    conn.close()


def fetch_data():
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()

    conn.close()
    return data