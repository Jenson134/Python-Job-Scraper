# Python Jobs Scraper API

A RESTful API that scrapes job listings from the official Python job board, stores them in a SQLite database, and exposes endpoints for querying and managing job data.

## Tech Stack

- Flask
- SQLite
- BeautifulSoup
- requests

---

## Overview

This project demonstrates backend development fundamentals including:

- Web scraping
- Data cleaning and transformation
- Relational database design
- REST API development
- Duplicate prevention logic
- Query filtering

The API scrapes job listings from the official Python job board (python.org/jobs), stores them locally, and makes them accessible through HTTP endpoints.

---

## Project Structure


├── main.py              # Flask API layer  
├── WebScraper.py        # Scraping and data processing logic  
├── DataBaseHandler.py   # Database management layer  
└── jobs.db              # SQLite database (auto-created)  

### Separation of Responsibilities

- **WebScraper** → Extracts and cleans job data  
- **DataBaseHandler** → Manages persistence  
- **Flask App (main.py)** → Exposes REST endpoints  

---

### Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

The API will start on:

http://127.0.0.1:5000

---

## API Endpoints

### Get All Jobs

GET /api/jobs  

Optional filter by title:

GET /api/jobs?title=Developer  

---

### Get a Single Job

GET /api/jobs/<id>  

Example:
GET /api/jobs/5  

---

### Trigger Scraping

POST /api/scrape  

This will:
- Scrape the latest job listings
- Insert new records into the database
- Prevent duplicate entries

---

### Delete All Records

POST /api/delete  

---

### Delete a Specific Record

POST /api/delete/<id>  

---

## Database Schema

```sql
CREATE TABLE jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_title VARCHAR(250) NOT NULL,
    company_name VARCHAR(250) NOT NULL,
    location VARCHAR(250) NOT NULL,
    date_posted VARCHAR(250) NOT NULL,
    tags VARCHAR(250) NOT NULL
);
```

Duplicate prevention is based on:

- job_title  
- company_name  
- date_posted  

---

## Purpose

This project was built to demonstrate backend development skills including API design, data ingestion workflows, database interaction, and structured application architecture.

---

## License

MIT License
