# AccuKnox — AI Security Engineer Trainee Assignment

**Candidate**: Nikhil Jangid  
**Email**: `nikhiljangid343@gmail.com`  
**GitHub**: [github.com/nikhiljangid120](https://github.com/nikhiljangid120)  

---

## Repository Structure

```text
accuknox-ai-security-assignment/
├── README.md
├── requirements.txt
├── assignment_1/
│   ├── 1_books_api_sqlite.py              # REST API -> SQLite -> Terminal display
│   ├── 2_student_scores_viz.py            # REST API -> Average -> Matplotlib bar chart
│   ├── 3_csv_users_import.py              # CSV validation -> SQLite upsert
│   ├── sample_data/
│   │   ├── student_scores.json            # Sample scores payload for local REST API
│   │   └── users.csv                      # Sample users CSV (includes invalid/duplicate edge cases)
│   ├── outputs/                           # Generated SQLite DBs & bar chart PNG
│   └── COMPLEX_CODE_LINKS.md              # Links to complex Python & Database codebases
├── assignment_2/
│   └── ASSIGNMENT_2_REPORT.md             # Self-rating, LLM Chatbot Architecture, Vector DB selection
└── assignment_3/
    └── SHOWCASE.md                        # Proudest project link + 3 lines on why it's hard
```

---

## Documented Assumptions

1. **Assignment 1.1 (Books API)**: Uses the public **Open Library Search REST API** (`https://openlibrary.org/search.json`) with `--query cybersecurity --limit 12` to retrieve `title`, `author`, and `publication_year`. Uniqueness is enforced on `(title, author)` so re-runs perform idempotent upserts rather than duplicating rows.
2. **Assignment 1.2 (Student Scores API)**: Since no external student-scores URL was provided, the script starts a lightweight ephemeral local HTTP REST server (`127.0.0.1:<ephemeral_port>/api/v1/scores`) serving `sample_data/student_scores.json` so real HTTP `GET` + JSON parsing is exercised reproducibly offline. An external URL can be passed via `--api-url`.
3. **Assignment 1.3 (CSV Import)**: Assumes emails are case-insensitive unique identifiers (`UNIQUE` constraint on normalized lowercase `email`). Rows with missing names or malformed email formats are logged and skipped rather than halting the batch.

---

## Quick Start (Assignment 1)

```bash
pip install -r requirements.txt

# 1. Fetch books from Open Library API -> SQLite -> display
python assignment_1/1_books_api_sqlite.py

# 2. Fetch student scores from REST API -> compute average -> save bar chart
python assignment_1/2_student_scores_viz.py

# 3. Validate & import CSV users into SQLite
python assignment_1/3_csv_users_import.py
```

---

## Assignment Links
* **Assignment 1 — Complex Code Links**: [`assignment_1/COMPLEX_CODE_LINKS.md`](./assignment_1/COMPLEX_CODE_LINKS.md)
* **Assignment 2 — AI/LLM Architecture & Vector DBs**: [`assignment_2/ASSIGNMENT_2_REPORT.md`](./assignment_2/ASSIGNMENT_2_REPORT.md)
* **Assignment 3 — Project Showcase**: [`assignment_3/SHOWCASE.md`](./assignment_3/SHOWCASE.md)
