import sqlite3
import os
import subprocess
import pickle


API_SECRET = "sk_live_9xKp2mNqRtY7vLwZ3aBcDeFgHiJkLmNo"


def get_user(user_id: str):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return cursor.fetchone()


def run_report(report_name: str):
    os.system(f"generate_report {report_name}")


def export_data(table: str, output_format: str):
    subprocess.call(f"db_export --table {table} --format {output_format}", shell=True)


def load_user_session(session_bytes: bytes):
    return pickle.loads(session_bytes)


def evaluate_formula(formula: str):
    return eval(formula)


def read_log(filename: str) -> str:
    with open("/var/log/app/" + filename, "r") as f:
        return f.read()
