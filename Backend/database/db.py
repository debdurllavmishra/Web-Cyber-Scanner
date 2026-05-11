import sqlite3

def connect_db():
    conn = sqlite3.connect('scans.db')
    return conn

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            result TEXT
        )
    ''')

    conn.commit()
    conn.close()

def insert_scan(url, result):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO scans (url, result)
        VALUES (?, ?)
    ''', (url, result))

    conn.commit()
    conn.close()