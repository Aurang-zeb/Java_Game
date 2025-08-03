import sqlite3

def initialize_db():
    conn = sqlite3.connect('quiz_users.db')
    c = conn.cursor()
    
    # Create users table
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 username TEXT UNIQUE,
                 password TEXT)''')
    
    # Create user stats table
    c.execute('''CREATE TABLE IF NOT EXISTS user_stats
                 (user_id INTEGER,
                 category TEXT,
                 correct INTEGER DEFAULT 0,
                 attempts INTEGER DEFAULT 0,
                 FOREIGN KEY(user_id) REFERENCES users(id))''')
    
    conn.commit()
    conn.close()

initialize_db()