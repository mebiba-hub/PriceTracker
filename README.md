# Price Tracker

A Python-based application designed to scrape and track product prices from e-commerce websites (including Komputronik) using Playwright, saving historical price data into a SQLite database.

---

## Tech Stack

* **Python 3.x**
* **Playwright** (Headless Browser Automation & Scraping)
* **SQLite** (Data Storage)

---

## Project Structure

* `main.py` – Core script that runs the application logic.
* `scraper.py` – Scraping logic for supported stores using Playwright.
* `database.py` – Database handler (creating tables, inserting and updating price logs).
* `requirements.txt` – Dependencies list.

---

## How to Download
```bash
git clone [https://github.com/mebiba-hub/PriceTracker.git](https://github.com/mebiba-hub/PriceTracker.git)
cd PriceTracker
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
pip install -r requirements.txt
playwright install
python main.py
