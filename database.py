import sqlite3

def create_database():
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()

    # Таблица для задач (без поля created_at)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            status TEXT DEFAULT 'pending',
            grup INTEGER DEFAULT 1
        )
    ''')

    conn.commit()
    conn.close()
    print("База данных для задач создана!")

if __name__ == '__main__':
    create_database()
