import sqlite3
import json
from datetime import datetime, timezone

DB_NAME = "accessibility_scans.db"

def connect():
    db = sqlite3.connect(DB_NAME)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            created_at TEXT NOT NULL,
            result_json TEXT NOT NULL
        )""")

def save_scan(url, result):
    with connect() as db:
        cur = db.execute("INSERT INTO scans(url, created_at, result_json) VALUES(?,?,?)",
                         (url, datetime.now(timezone.utc).isoformat(),
                          json.dumps(result)))
        return cur.lastrowid

def get_history():
    with connect() as db:
        rows = db.execute("SELECT id,url,created_at,result_json FROM scans ORDER BY id DESC LIMIT 30").fetchall()
    output = []
    for row in rows:
        result = json.loads(row["result_json"])
        output.append({"id": row["id"], "url": row["url"],
                       "created_at": row["created_at"], "score": result["score"],
                       "issue_count": sum(i["count"] for i in result["issues"])})
    return output

def get_scan(scan_id):
    with connect() as db:
        row = db.execute("SELECT * FROM scans WHERE id=?", (scan_id,)).fetchone()
    if not row:
        return None
    result = json.loads(row["result_json"])
    result.update({"scan_id": row["id"], "created_at": row["created_at"]})
    return result
