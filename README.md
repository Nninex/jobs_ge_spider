# jobs_ge_spider
# README.md

## Overview

This script scrapes website ranking data from **top.ge** and saves the results into either a **JSON** or **CSV** file.
It uses **requests**, **BeautifulSoup**, and **Python’s standard libraries** for data extraction and file handling.

The script accepts two command-line arguments:

1. Output file format (`json` or `csv`)
2. Number of pages to scrape (positive integer)

---

## Requirements

Install dependencies with:

```bash
pip install requests beautifulsoup4
```

Python version: **3.8+**

---

## Usage

Run the script with:

```bash
python3 main.py <format> <page_number>
```

### Parameters

* `<format>` – output format. Must be either `json` or `csv`.
* `<page_number>` – positive integer. The number of pages to scrape from top.ge.

### Example

Scrape the first 10 pages and save as JSON:

```bash
python3 main.py json 10
```

Scrape the first 5 pages and save as CSV:

```bash
python3 main.py csv 5
```

---

## Output

Depending on the chosen format, the script generates one of:

* `result.json` – structured JSON file with scraped data.
* `result.csv` – CSV file with scraped data.

Each record contains:

* **link** – website URL
* **category** – site category
* **description** – site description
* **views** – daily view count (integer)
* **image** – preview image link

---

## Error Handling

* If wrong number of arguments are provided → exits with usage message.
* If `<page_number>` is not an integer or ≤ 0 → exits with error.
* If `<format>` is not `json` or `csv` → exits with error.
* File writing errors are caught and displayed.

---

## Development Notes

* Planned features include improved CLI argument parsing with `typer` and branching for new features before merging into `main`.
* Current implementation uses **manual `sys.argv` parsing**.
