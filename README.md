# Automated Web Scraper with Scheduler (Batch Version)

## Overview

This project is a simple automated web scraping tool built using Python.  
It extracts website titles from multiple URLs, stores the data in a database, and displays stored results.

The system supports **batch scraping**, allowing multiple websites to be processed automatically in a single run.

---

## Features

- Scrape multiple websites at once (Batch Processing)
- Extract website title using BeautifulSoup
- Store scraped data in SQLite database
- Handle errors for invalid or unreachable websites
- View stored scraping history
- Simple menu-driven interface

---

## Technologies Used

- Python
- Requests
- BeautifulSoup (bs4)
- SQLite3
- datetime module

---

## Project Structure

```text
scraper_project/
│
├── main.py # Main program (menu system)
├── scraper.py # Web scraping logic
├── database.py # SQLite database operations
├── scraper.db # Auto-generated database file
├── requirements.txt # Dependencies
└── README.md # Project documentation