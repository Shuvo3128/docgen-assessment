"""Very small SQLite layer that keeps a record of every generated document."""

import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "documents.db"


def get_connection(db_path=None):
    conn = sqlite3.connect(db_path or DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=None):
    conn = get_connection(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            applicant_name TEXT NOT NULL,
            file_path TEXT NOT NULL,
            total_amount REAL NOT NULL,
            created_at TEXT NOT NULL,
            application_date TEXT
        )
        """
    )

    # Migrate the existing database without deleting records.
    columns = [
        row["name"]
        for row in conn.execute(
            "PRAGMA table_info(documents)"
        ).fetchall()
    ]

    if "application_date" not in columns:
        conn.execute(
            "ALTER TABLE documents ADD COLUMN application_date TEXT"
        )

    # Use created_at date for existing records.
    conn.execute(
        """
        UPDATE documents
        SET application_date = substr(created_at, 1, 10)
        WHERE application_date IS NULL
        """
    )

    conn.commit()
    conn.close()


def save_document(
    applicant_name,
    file_path,
    total_amount,
    db_path=None,
    application_date=None,
):
    """Insert a record and return its new id."""
    conn = get_connection(db_path)

    created_at = datetime.now().isoformat()

    if application_date is None:
        application_date = created_at[:10]

    cur = conn.execute(
        "INSERT INTO documents "
        "(applicant_name, file_path, total_amount, created_at, application_date) "
        "VALUES (?, ?, ?, ?, ?)",
        (
            applicant_name,
            file_path,
            total_amount,
            created_at,
            application_date,
        ),
    )

    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id


def list_documents(db_path=None):
    """Return all document records, newest first."""
    conn = get_connection(db_path)
    rows = conn.execute("SELECT * FROM documents ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def search_documents(name, db_path=None):
    """Return records whose applicant name contains `name` (case-insensitive)."""
    conn = get_connection(db_path)
    query = "SELECT * FROM documents WHERE applicant_name LIKE ? ORDER BY id DESC"
    rows = conn.execute(query, (f"%{name}%",)).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_document(doc_id, db_path=None):
    conn = get_connection(db_path)
    row = conn.execute(
        "SELECT * FROM documents WHERE id = ?",
        (doc_id,),
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def monthly_report(year, db_path=None):
    """Return document counts and total amounts for each month."""
    conn = get_connection(db_path)

    rows = conn.execute(
        """
        WITH RECURSIVE months(month_number) AS (
            SELECT 1
            UNION ALL
            SELECT month_number + 1
            FROM months
            WHERE month_number < 12
        ),
        calendar AS (
            SELECT printf('%04d-%02d', ?, month_number) AS month
            FROM months
        )
        SELECT
            calendar.month AS month,
            COUNT(documents.id) AS document_count,
            COALESCE(
                ROUND(SUM(documents.total_amount), 2),
                0
            ) AS total_amount
        FROM calendar
        LEFT JOIN documents
            ON substr(documents.application_date, 1, 7)
                = calendar.month
        GROUP BY calendar.month
        ORDER BY calendar.month
        """,
        (year,),
    ).fetchall()

    conn.close()
    return [dict(r) for r in rows]