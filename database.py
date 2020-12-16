import sqlite3

DB_PATH = 'bot.db'


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS warnings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            guild_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            moderator_id INTEGER NOT NULL,
            reason TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS economy (
            guild_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            balance INTEGER DEFAULT 0,
            PRIMARY KEY (guild_id, user_id)
        )
    ''')

    connection.commit()
    connection.close()


def add_warning(guild_id, user_id, moderator_id, reason):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        'INSERT INTO warnings (guild_id, user_id, moderator_id, reason) VALUES (?, ?, ?, ?)',
        (guild_id, user_id, moderator_id, reason)
    )

    connection.commit()
    connection.close()


def get_warnings(guild_id, user_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        'SELECT * FROM warnings WHERE guild_id = ? AND user_id = ? ORDER BY created_at DESC',
        (guild_id, user_id)
    )

    rows = cursor.fetchall()
    connection.close()
    return rows


def clear_warnings(guild_id, user_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        'DELETE FROM warnings WHERE guild_id = ? AND user_id = ?',
        (guild_id, user_id)
    )

    connection.commit()
    connection.close()


def get_balance(guild_id, user_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        'SELECT balance FROM economy WHERE guild_id = ? AND user_id = ?',
        (guild_id, user_id)
    )

    row = cursor.fetchone()
    connection.close()
    return row['balance'] if row else 0


def add_balance(guild_id, user_id, amount):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        'INSERT INTO economy (guild_id, user_id, balance) VALUES (?, ?, ?) '
        'ON CONFLICT(guild_id, user_id) DO UPDATE SET balance = balance + excluded.balance',
        (guild_id, user_id, amount)
    )

    connection.commit()
    connection.close()

# tidy up
