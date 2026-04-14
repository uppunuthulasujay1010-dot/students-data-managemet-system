import sqlite3

def connect():
    return sqlite3.connect("students.db")

def create_table():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER,
            course TEXT,
            marks REAL
        )
    """)
    conn.commit()
    conn.close()

def add_student(student):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students VALUES (123, sujay, 25, python, 75)",
                   (student.student_id, student.name, student.age, student.course, student.marks))
    conn.commit()
    conn.close()

def view_students():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()
    return rows

def search_student(student_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def update_student(student):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE students 
        SET name=?, age=?, course=?, marks=? 
        WHERE id=?
    """, (student.name, student.age, student.course, student.marks, student.student_id))
    conn.commit()
    conn.close()

def delete_student(student_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()