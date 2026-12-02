# AccuKnox AI Security Engineer Trainee Assignment

Name: Nikhil Jangid  
Email: nikhiljangid343@gmail.com  
GitHub: [github.com/nikhiljangid120](https://github.com/nikhiljangid120)  

## Folder Structure

```text
accuknox-ai-security-assignment/
├── README.md
├── requirements.txt
├── assignment_1/
│   ├── 1_books_api_sqlite.py
│   ├── 2_student_scores_viz.py
│   ├── 3_csv_users_import.py
│   ├── sample_data/
│   │   ├── student_scores.json
│   │   └── users.csv
│   ├── outputs/
│   └── COMPLEX_CODE_LINKS.md
├── assignment_2/
│   └── ASSIGNMENT_2_REPORT.md
└── assignment_3/
    └── SHOWCASE.md
```

## Assumptions

1. **Books API (`1_books_api_sqlite.py`)**: Uses the public Open Library Search API (`https://openlibrary.org/search.json`) with `--query cybersecurity --limit 12`. Records are deduplicated on `(title, author)` so running the script multiple times updates existing rows instead of creating duplicates.
2. **Student Scores API (`2_student_scores_viz.py`)**: Since no external endpoint was given in the prompt, the script spins up a small local HTTP server serving `sample_data/student_scores.json` so it still exercises a real HTTP GET request and JSON parsing offline. You can also pass `--api-url` for any live endpoint.
3. **CSV Import (`3_csv_users_import.py`)**: Treats email (lowercased) as the unique key. Rows with empty names or invalid email formats are logged and skipped instead of crashing the import.

## How to Run Assignment 1

```bash
pip install -r requirements.txt

python assignment_1/1_books_api_sqlite.py
python assignment_1/2_student_scores_viz.py
python assignment_1/3_csv_users_import.py
```

## Links to Answers
* Assignment 1 (Complex Code Links): [`assignment_1/COMPLEX_CODE_LINKS.md`](./assignment_1/COMPLEX_CODE_LINKS.md)
* Assignment 2 (Architecture & Vector DBs): [`assignment_2/ASSIGNMENT_2_REPORT.md`](./assignment_2/ASSIGNMENT_2_REPORT.md)
* Assignment 3 (Project Showcase): [`assignment_3/SHOWCASE.md`](./assignment_3/SHOWCASE.md)
