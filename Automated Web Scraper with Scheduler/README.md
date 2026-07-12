# Automated Web Scraper with Scheduler

A simple Python project that automatically scrapes data from a website at scheduled intervals and stores the collected data in an SQLite database.

The scraped data can also be exported to a CSV file.

## Technologies Used

- Python
- BeautifulSoup
- Requests
- Celery
- Redis
- SQLite
- CSV

## Features

- Scrapes quote data from a website
- Extracts quote text and author names
- Stores scraped data in SQLite
- Automatically runs the scraper every 5 minutes
- Uses Celery for background tasks
- Uses Celery Beat for task scheduling
- Exports stored data to CSV

## Project Structure

```text
web-scraper/
│
├── scraper.py
├── tasks.py
├── celery_app.py
├── database.py
├── export_csv.py
├── requirements.txt
└── README.md
```

## Installation

Clone or download the project and open the project folder.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Running the Project

Make sure Redis is running.

Start the Celery worker:

```bash
celery -A celery_app.app worker --loglevel=info
```

Start Celery Beat in another terminal:

```bash
celery -A celery_app.app beat --loglevel=info
```

The scraper will automatically run every 5 minutes and store the scraped quotes in the SQLite database.

## Export Data to CSV

Run:

```bash
python export_csv.py
```

The collected data will be exported to:

```text
quotes.csv
```

## How It Works

```text
Celery Beat
     ↓
Schedules Task
     ↓
Celery Worker
     ↓
Web Scraper
     ↓
BeautifulSoup
     ↓
SQLite Database
     ↓
CSV Export
```

## Purpose

The purpose of this project is to demonstrate automated web scraping, background task execution, periodic task scheduling, database storage, and CSV export using Python.
