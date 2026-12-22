from contextlib import contextmanager
import json
import os
import sqlite3

DB = "quiz.db"


@contextmanager
def connect():
    con = sqlite3.connect(DB)
    try:
        with con:
            yield con
    finally:
        con.close()


def setup():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY, question TEXT NOT NULL, correct TEXT NOT NULL,
            wrong1 TEXT, wrong2 TEXT, wrong3 TEXT, category TEXT, explanation TEXT)""")


def rows(sql, params=()):
    """Run a SELECT and return a list of dictionaries."""
    with connect() as con:
        cur = con.execute(sql, params)
        cols = [c[0] for c in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]


def add_question(question, correct, wrong1, wrong2, wrong3, category=""):
    answers = [correct.strip(), wrong1.strip(), wrong2.strip(), wrong3.strip()]
    if not question.strip() or not all(answers):
        raise ValueError("the question and all four answers are needed")
    if len(set(a.lower() for a in answers)) < 4:
        raise ValueError("the four answers must all be different")
    with connect() as con:
        con.execute(
            """INSERT INTO questions (question, correct, wrong1, wrong2, wrong3, category)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (question.strip(), answers[0], answers[1], answers[2], answers[3], category.strip()))


def set_explanation(question_id, text):
    with connect() as con:
        con.execute("UPDATE questions SET explanation = ? WHERE id = ?", (text, question_id))


def delete_question(question_id):
    with connect() as con:
        con.execute("DELETE FROM questions WHERE id = ?", (question_id,))


def add_many(items):
    """items is a list of tuples from api.import_questions(). Returns how many were saved."""
    saved = 0
    for item in items:
        try:
            add_question(*item)
            saved += 1
        except ValueError:
            pass            # skip a bad question and carry on
    return saved


def export(path="docs/data.json"):
    data = {"questions": rows("SELECT * FROM questions")}
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    return path