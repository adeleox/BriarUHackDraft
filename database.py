import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    cursor.execute("DROP TABLE IF EXISTS players")
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("DROP TABLE IF EXISTS rosters")
    
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            balance INTEGER,
            role TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE players (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            goals INTEGER,
            assists INTEGER,
            cost INTEGER
        )
    """)
    
    cursor.execute("""
        CREATE TABLE rosters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            player_id INTEGER
        )
    """)
    
    cursor.execute("INSERT INTO users (username, balance, role) VALUES ('guest', 50000, 'user')")
    
    all_players = [
        ("Garrett Graham", 45, 30, 200000),
        ("John Logan", 35, 50, 180000),
        ("Dean Di-Laurentis", 25, 40, 150000),
        ("John Tucker", 15, 60, 140000),
        ("Justin Bieber", 2, 1, 50000),
        ("Zach Hyman", 54, 23, 250000),
        ("Devon Levi", 0, 2, 90000),
        ("Jason Zucker", 14, 18, 110000),
        ("Connor McDavid", 32, 100, 500000),
        ("Sidney Crosby", 42, 52, 400000),
        ("Auston Matthews", 69, 38, 480000)
    ]
    
    for player in all_players:
        cursor.execute(f"INSERT INTO players (name, goals, assists, cost) VALUES ('{player[0]}', {player[1]}, {player[2]}, {player[3]})")
        
    conn.commit()
    conn.close()

def get_players():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM players")
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    init_db()