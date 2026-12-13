
import sqlite3
import json
import os
from datetime import datetime

DATABASE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "database",
    "analysis_history.db"
)


def initialize_database():

    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            match_score REAL,
            skill_score REAL,
            similarity_score REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(results):

    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        INSERT INTO analyses (
            match_score,
            skill_score,
            similarity_score,
            matched_skills,
            missing_skills,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        results["match_score"],
        results["skill_score"],
        results["similarity_score"],
        json.dumps(results["matched_skills"]),
        json.dumps(results["missing_skills"]),
        datetime.now().strftime("%d-%m-%Y %I:%M %p")
    ))

    connection.commit()
    connection.close()


def get_analysis_history():

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    records = connection.execute("""
        SELECT * FROM analyses
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    history = []

    for record in records:

        item = dict(record)

        item["matched_skills"] = json.loads(
            item["matched_skills"]
        )

        item["missing_skills"] = json.loads(
            item["missing_skills"]
        )

        history.append(item)

    return history

