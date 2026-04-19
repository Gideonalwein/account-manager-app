import sqlite3

DB_PATH = "data/accounts.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn

def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT NOT NULL,
            holder_name TEXT NOT NULL,
            email TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def insert_account(project_name, holder_name, email, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO accounts (project_name, holder_name, email, password)
        VALUES (?, ?, ?, ?)
    """, (project_name, holder_name, email, password))
    conn.commit()
    conn.close()
def get_all_accounts():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, project_name, holder_name, email, password FROM accounts")
    rows = cursor.fetchall()
    conn.close()
    return rows
def delete_account(account_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM accounts WHERE id = ?", (account_id,))
    conn.commit()
    conn.close()
def update_account(account_id, project_name, holder_name, email, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE accounts
        SET project_name = ?, holder_name = ?, email = ?, password = ?
        WHERE id = ?
    """, (project_name, holder_name, email, password, account_id))
    conn.commit()
    conn.close()