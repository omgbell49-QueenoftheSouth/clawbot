from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sqlite3
import time

DB_PATH = Path("bell/logs/bell_memory.db")


SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS tasks (
    id TEXT PRIMARY KEY,
    goal TEXT NOT NULL,
    status TEXT NOT NULL,
    result TEXT,
    timestamp REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS actions (
    id TEXT PRIMARY KEY,
    task_id TEXT NOT NULL,
    action_type TEXT NOT NULL,
    parameters TEXT NOT NULL,
    outcome TEXT,
    timestamp REAL NOT NULL,
    FOREIGN KEY (task_id) REFERENCES tasks(id)
);

CREATE TABLE IF NOT EXISTS reflections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id TEXT NOT NULL,
    insight TEXT NOT NULL,
    improvement TEXT,
    metrics_json TEXT,
    timestamp REAL NOT NULL,
    FOREIGN KEY (task_id) REFERENCES tasks(id)
);

CREATE TABLE IF NOT EXISTS skills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    state TEXT NOT NULL,
    steps_json TEXT NOT NULL,
    failure_notes TEXT,
    success_rate REAL DEFAULT 0,
    timestamp REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS policy_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id TEXT NOT NULL,
    action_id TEXT NOT NULL,
    decision TEXT NOT NULL,
    rule_id TEXT NOT NULL,
    reason TEXT NOT NULL,
    timestamp REAL NOT NULL
);
"""


@dataclass(slots=True)
class RetrievedMemory:
    namespace: str
    content: str
    relevance: float


def initialize_db(db_path: Path = DB_PATH) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.executescript(SCHEMA_SQL)
        conn.commit()


def connect(db_path: Path = DB_PATH) -> sqlite3.Connection:
    initialize_db(db_path)
    return sqlite3.connect(db_path)


def log_task_start(conn: sqlite3.Connection, task_id: str, goal: str) -> None:
    conn.execute(
        "INSERT INTO tasks(id, goal, status, timestamp) VALUES (?, ?, ?, ?)",
        (task_id, goal, "running", time.time()),
    )
    conn.commit()


def log_task_end(conn: sqlite3.Connection, task_id: str, status: str, result: str) -> None:
    conn.execute(
        "UPDATE tasks SET status=?, result=? WHERE id=?",
        (status, result, task_id),
    )
    conn.commit()
