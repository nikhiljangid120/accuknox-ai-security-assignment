# AccuKnox AI Security Engineer Trainee Assignment

Nikhil Jangid | nikhiljangid343@gmail.com | [GitHub](https://github.com/nikhiljangid120)

This repo has my solutions for all three parts of the AccuKnox AI Security Engineer Trainee assignment.

## Structure

- `assignment_1/`: The three Python/SQLite scripts, sample input files, generated SQLite DBs/chart, and links to my existing Python and database code.
- `assignment_2/ASSIGNMENT_2_REPORT.md`: My A/B/C self-rating, LLM chatbot architecture, and vector database comparison.
- `assignment_3/SHOWCASE.md`: Link to the project I am proudest of and 3 lines on why it was hard to build.

## Assumptions

- **Books API (`1_books_api_sqlite.py`)**: Uses the public Open Library Search API (`https://openlibrary.org/search.json`) with `query="cybersecurity"` and `limit=12`. I added a unique constraint on `(title, author)` so running the script again updates the row instead of inserting duplicates.
- **Student Scores API (`2_student_scores_viz.py`)**: Since no external API URL was given, the script starts a small local HTTP server serving `sample_data/student_scores.json` so it still makes a real HTTP GET call and parses JSON. You can also pass `--api-url` to point it at any live endpoint.
- **CSV Import (`3_csv_users_import.py`)**: Treats lowercased email as unique. Any row with a blank name or invalid email format gets logged and skipped instead of breaking the whole import.

## Running Assignment 1

```bash
pip install -r requirements.txt

python assignment_1/1_books_api_sqlite.py
python assignment_1/2_student_scores_viz.py
python assignment_1/3_csv_users_import.py
```
