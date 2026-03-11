# Hacker News Web Scraper 📰

A clean, modular Python script that scrapes the front page of [Hacker News](https://news.ycombinator.com/). It extracts the title and URL of each trending article and exports the data into a structured CSV file. This project demonstrates foundational data extraction, HTML parsing, and file handling in Python.



## Features
* **Modular Design:** Built with a clear separation of concerns (Fetch -> Parse -> Save) making the code easy to read and maintain.
* **Resilient Fetching:** Uses the `requests` library with a custom `User-Agent` header and timeout handling to safely request data without getting blocked.
* **Precise Parsing:** Utilizes `BeautifulSoup4` to navigate the DOM tree and accurately extract specific HTML elements and attributes.
* **Automated Export:** Automatically formats the parsed data and writes it to `hacker_news_frontpage.csv` using Python's built-in `csv.DictWriter`.

## Prerequisites
You will need Python 3 installed, along with two external libraries. You can install the dependencies using pip:

```bash
pip install requests beautifulsoup4
