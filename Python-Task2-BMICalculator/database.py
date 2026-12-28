import sqlite3
import csv
from datetime import datetime

DATABASE_NAME = "bmi_records.db"


def create_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_table():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT,
            height REAL NOT NULL,
            weight REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            recorded_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_record(name, age, gender, height, weight, bmi, category):

    connection = create_connection()
    cursor = connection.cursor()

    recorded_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO bmi_records
        (name, age, gender, height, weight, bmi, category, recorded_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        name,
        age,
        gender,
        height,
        weight,
        bmi,
        category,
        recorded_at
    ))

    connection.commit()
    connection.close()


def get_all_records():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, age, gender, height, weight,
               bmi, category, recorded_at
        FROM bmi_records
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records


def delete_record(record_id):

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM bmi_records WHERE id = ?",
        (record_id,)
    )

    connection.commit()

    deleted = cursor.rowcount > 0

    connection.close()

    return deleted


def clear_all_records():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM bmi_records")

    connection.commit()
    connection.close()


def export_to_csv(file_path):

    records = get_all_records()

    if not records:
        return False

    headers = [
        "ID",
        "Name",
        "Age",
        "Gender",
        "Height (cm)",
        "Weight (kg)",
        "BMI",
        "Category",
        "Recorded At"
    ]

    with open(
        file_path,
        mode="w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(headers)
        writer.writerows(records)

    return True