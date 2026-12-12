# DataFlow — Python Data Processing and SQLite Integration

DataFlow is a collection of three Python tasks developed for the AccuKnox AI Security Engineer technical assignment. It demonstrates REST API integration, JSON and CSV data processing, SQLite database operations, and data visualization.

## Tasks

| Task | Description | Technologies |
| --- | --- | --- |
| 1. API Data Retrieval and Storage | Fetch book information from Open Library, store it in SQLite, and display the stored records. | Python, Requests, SQLite |
| 2. Data Processing and Visualization | Fetch student exam scores, calculate their average, and generate a bar chart. | Python, Requests, Matplotlib |
| 3. CSV Data Import | Read user information from a CSV file and insert it into SQLite. | Python, Pandas, SQLite |

## Project Structure

```text
DataFlow/
├── task_1_api_storage/
│   ├── fetch_data.py
│   ├── database.py
│   └── main.py
├── task_2_student_analysis/
│   ├── fetch_score.py
│   ├── visualization.py
│   └── main.py
├── task_3_csv_import/
│   ├── data.csv
│   ├── database.py
│   └── main.py
└── README.md
```

The SQLite database files and chart image are generated during execution. Each task can be run independently.

## Installation

Open a terminal in the project root. Python 3 and pip are required.

Create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv dataflow
.\dataflow\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install requests pandas matplotlib
```

SQLite is available through Python's built-in `sqlite3` module and does not require a separate installation.

## Usage

### Task 1 — API Data Retrieval and Storage

Data source: [Open Library Search API](https://openlibrary.org/dev/docs/api/search)

The script fetches 10 Python-related books, extracts their titles, authors and first publication years, converts author lists into strings, and stores the records in `inventory.db`. Parameterized queries and `executemany()` are used for bulk insertion. A composite unique constraint and `INSERT OR IGNORE` prevent repeated insertion of identical complete records.

Run from the project root:

```powershell
cd task_1_api_storage
python main.py
cd ..
```

Example output:

```text
Database connected successfully.
Books fetched from API: 10
Total books in database: 10
...
Books stored successfully.
```

### Task 2 — Data Processing and Visualization

Data source: [Student Engagement and Performance dataset](https://huggingface.co/datasets/vunderkind/student-engagement-and-performance), accessed through the Hugging Face Dataset Viewer API.

The script extracts student IDs and final exam scores, calculates the arithmetic mean, and creates a Matplotlib bar chart with a horizontal average reference line. The chart is saved as `student_scores.png` at 300 DPI.

```powershell
cd task_2_student_analysis
python main.py
cd ..
```

Observed result: 50 student records with an average exam score of **84.74**. The result may change if the source data changes.

### Task 3 — CSV Data Import

The script reads the local `data.csv` file using Pandas, converts rows into tuples, and inserts them into the `users` table in `data_csv.db`. A unique email constraint and `INSERT OR IGNORE` prevent duplicate email entries.

The sample CSV contains fictional user information with `name` and `email` columns.

```powershell
cd task_3_csv_import
python main.py
cd ..
```

Observed result: five user records stored and displayed. Repeated execution with the same sample CSV maintains the same record count.

## Error Handling and Testing

- Tasks 1 and 2 validate HTTP responses and handle request-related exceptions.
- Task 1 also handles SQLite errors.
- Task 2 checks for empty datasets before calculating the average.
- Task 3 includes handlers for missing CSV files, empty files, CSV parsing errors, and SQLite errors.
- Normal execution was verified for all three tasks. Duplicate prevention was verified for Tasks 1 and 3. API failure handling and empty-list handling (Task 2) were also tested.

The project is intended as a small assignment implementation. It assumes the expected input fields and valid data types; comprehensive schema validation and automated tests are outside its current scope.

## Author

Hrishikesh Kumar Chaudhary
