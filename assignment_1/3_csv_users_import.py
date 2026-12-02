#!/usr/bin/env python3
"""
Assignment 1.3 — CSV Data Import to a Database
Reads user records from a CSV file, validates names and email addresses,
quarantines/logs malformed rows, and performs idempotent parameterized upserts
into a local SQLite database.
"""

from __future__ import annotations

import argparse
import csv
import logging
import re
import sqlite3
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CSV = BASE_DIR / "sample_data" / "users.csv"
DEFAULT_DB = BASE_DIR / "outputs" / "users.db"

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def init_db(conn: sqlite3.Connection) -> None:
    """Initialize users table with unique normalized email constraint."""
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                role TEXT NOT NULL DEFAULT 'viewer',
                updated_at TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )


def import_csv_to_sqlite(csv_path: Path, db_path: Path) -> tuple[int, int]:
    """Validate and upsert CSV rows into SQLite; returns (valid_count, skipped_count)."""
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    valid_rows: list[tuple[str, str, str]] = []
    skipped_count = 0

    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        for line_num, row in enumerate(reader, start=2):
            name = str(row.get("name") or "").strip()
            email = str(row.get("email") or "").strip().lower()
            role = str(row.get("role") or "viewer").strip().lower()

            if not name or not EMAIL_REGEX.match(email):
                logger.warning("Skipping invalid row at line %d: %s", line_num, dict(row))
                skipped_count += 1
                continue

            valid_rows.append((name, email, role))

    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        init_db(conn)
        with conn:
            conn.executemany(
                """
                INSERT INTO users (name, email, role)
                VALUES (?, ?, ?)
                ON CONFLICT(email) DO UPDATE SET
                    name = excluded.name,
                    role = excluded.role,
                    updated_at = datetime('now')
                """,
                valid_rows,
            )

        stored = conn.execute("SELECT id, name, email, role FROM users ORDER BY id ASC").fetchall()
        print(f"\n{'ID':<4} | {'Name':<20} | {'Email':<30} | {'Role':<15}")
        print("-" * 78)
        for uid, uname, uemail, urole in stored:
            print(f"{uid:<4} | {uname:<20} | {uemail:<30} | {urole:<15}")
        print(f"\nSummary: {len(valid_rows)} valid rows processed, {skipped_count} invalid rows skipped, {len(stored)} unique users in DB.")

    return len(valid_rows), skipped_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Import validated CSV users into SQLite.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Path to input CSV file")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="Path to output SQLite DB")
    args = parser.parse_args()

    import_csv_to_sqlite(args.csv, args.db)


if __name__ == "__main__":
    main()
