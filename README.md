# Web Scraper for Headlines and Quotes

## Project Description
A beginner-friendly Python web scraper that collects quotes, authors and tags from a public practice website.

## Technologies Used
- Python 3
- Requests
- BeautifulSoup
- JSON

## Features
- Fetches webpage content using HTTP requests.
- Extracts quotes and author names.
- Collects quote tags.
- Supports multiple pages.
- Saves results in JSON and TXT files.
- Displays a scraping summary.

## Data Source
https://quotes.toscrape.com/

This website is designed for practicing web scraping.

## Responsible Scraping
- Uses a descriptive User-Agent.
- Uses a 10-second request timeout.
- Waits one second between page requests.
- Does not access private or login-protected information.

## How to Run
1. Install Python.
2. Install dependencies using `pip install requests beautifulsoup4`.
3. Run `python scraper.py`.

## Output Files
- quotes.json
- quotes.txt
