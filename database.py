import sqlite3

DB_NAME = "flights.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT,
            departure TEXT,
            destination TEXT,
            date TEXT,
            seat_number TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_reservation(name, flight_number, departure, destination, date, seat_number):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, flight_number, departure, destination, date, seat_number))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id

def get_all_reservations():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations ORDER BY id DESC')
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_reservation(res_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations WHERE id = ?', (res_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def update_reservation(res_id, name, flight_number, departure, destination, date, seat_number):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE reservations
        SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
        WHERE id=?
    ''', (name, flight_number, departure, destination, date, seat_number, res_id))
    conn.commit()
    conn.close()

def delete_reservation(res_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM reservations WHERE id=?', (res_id,))
    conn.commit()
    conn.close()
