#!/usr/bin/env python3
"""
Assignment 1.1 — API Data Retrieval and Storage
Fetches book metadata (title, author, publication_year) from the Open Library
REST API, persists it idempotently into a local SQLite database using
parameterized queries, and displays the stored records.
"""

from __future__ import annotations

import argparse
import json
import logging
import sqlite3
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

DEFAULT_DB_PATH = Path(__file__).resolve().parent / "outputs" / "books.db"
OPEN_LIBRARY_URL = "https://openlibrary.org/search.json"


@dataclass(frozen=True)
class BookRecord:
    title: str
    author: str
    publication_year: int | None


def fetch_books_from_api(
    query: str,
    limit: int = 15,
    timeout_sec: int = 10,
    max_retries: int = 3,
) -> list[BookRecord]:
    """Fetch book records from Open Library REST API with retry/backoff."""
    params = urllib.parse.urlencode(
        {
            "q": query,
            "limit": limit,
            "fields": "title,author_name,first_publish_year",
        }
    )
    url = f"{OPEN_LIBRARY_URL}?{params}"
    headers = {"User-Agent": "AccuKnox-Assignment/1.0 (nikhiljangid343@gmail.com)"}

    last_err: Exception | None = None
    for attempt in range(1, max_retries + 1):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                if resp.status != 200:
                    raise RuntimeError(f"Unexpected HTTP status: {resp.status}")
                payload = json.loads(resp.read().decode("utf-8"))
            break
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, RuntimeError) as exc:
            last_err = exc
            wait_sec = 1.5 * attempt
            logger.warning("Attempt %d/%d failed (%s). Retrying in %.1fs...", attempt, max_retries, exc, wait_sec)
            time.sleep(wait_sec)
    else:
        raise RuntimeError(f"Failed to fetch books after {max_retries} attempts: {last_err}")

    docs = payload.get("docs", [])
    if not isinstance(docs, list):
        raise ValueError("Invalid API response shape: 'docs' is not a list")

    records: list[BookRecord] = []
    for item in docs:
        title = str(item.get("title") or "").strip()
        authors = item.get("author_name") or []
        author = str(authors[0]).strip() if isinstance(authors, list) and authors else "Unknown"
        raw_year = item.get("first_publish_year")
        pub_year = int(raw_year) if isinstance(raw_year, int) and 1400 <= raw_year <= 2100 else None

        if title:
            records.append(BookRecord(title=title, author=author, publication_year=pub_year))

    return records


def init_db(conn: sqlite3.Connection) -> None:
    """Create the books table with a uniqueness constraint for idempotent upserts."""
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER,
                fetched_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE(title, author)
            )
            """
        )


def upsert_books(conn: sqlite3.Connection, books: list[BookRecord]) -> int:
    """Insert or update books inside a single atomic transaction."""
    with conn:
        conn.executemany(
            """
            INSERT INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
            ON CONFLICT(title, author) DO UPDATE SET
                publication_year = COALESCE(excluded.publication_year, books.publication_year),
                fetched_at = datetime('now')
            """,
            [(b.title, b.author, b.publication_year) for b in books],
        )
    return len(books)


def display_books(conn: sqlite3.Connection) -> None:
    """Query and print stored books in a clean aligned table."""
    rows = conn.execute(
        "SELECT id, title, author, publication_year FROM books ORDER BY id ASC"
    ).fetchall()

    print(f"\n{'ID':<4} | {'Title':<48} | {'Author':<26} | {'Year':<6}")
    print("-" * 94)
    for row_id, title, author, year in rows:
        t_disp = (title[:45] + "...") if len(title) > 48 else title
        a_disp = (author[:23] + "...") if len(author) > 26 else author
        y_disp = str(year) if year is not None else "N/A"
        print(f"{row_id:<4} | {t_disp:<48} | {a_disp:<26} | {y_disp:<6}")
    print(f"\nTotal books in SQLite: {len(rows)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch books from REST API and store in SQLite.")
    parser.add_argument("--query", default="cybersecurity", help="Search query for Open Library API")
    parser.add_argument("--limit", type=int, default=12, help="Maximum number of books to fetch")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH, help="Output SQLite database path")
    args = parser.parse_args()

    args.db.parent.mkdir(parents=True, exist_ok=True)
    logger.info("Fetching up to %d books for query='%s'...", args.limit, args.query)
    books = fetch_books_from_api(query=args.query, limit=args.limit)
    logger.info("Parsed %d valid book records from API.", len(books))

    with sqlite3.connect(args.db) as conn:
        init_db(conn)
        count = upsert_books(conn, books)
        logger.info("Upserted %d records into %s", count, args.db)
        display_books(conn)


if __name__ == "__main__":
    main()
