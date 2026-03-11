import csv
import requests
from bs4 import BeautifulSoup
from typing import List, Dict

def fetch_html(url: str) -> str:
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching data from {url}: {e}")
        return ""

def parse_articles(html_content: str) -> List[Dict[str, str]]:
    if not html_content:
        return []

    soup = BeautifulSoup(html_content, 'html.parser')
    articles = []
    
    item_rows = soup.find_all('tr', class_='athing')

    for row in item_rows:
        title_span = row.find('span', class_='titleline')
        
        if title_span:
            link_tag = title_span.find('a')
            
            title = link_tag.text
            link = link_tag['href']

            articles.append({
                'title': title,
                'link': link
            })

    return articles

def save_to_csv(data: List[Dict[str, str]], filename: str) -> None:
    if not data:
        print("No data to save.")
        return

    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['title', 'link'])
            writer.writeheader()
            writer.writerows(data)
        print(f"Successfully saved {len(data)} articles to {filename}")
    except IOError as e:
        print(f"Error writing to file {filename}: {e}")

if __name__ == "__main__":
    TARGET_URL = "https://news.ycombinator.com/"
    OUTPUT_FILE = "hacker_news_frontpage.csv"

    print("Starting Hacker News scraper...")
    
    html = fetch_html(TARGET_URL)
    extracted_articles = parse_articles(html)
    save_to_csv(extracted_articles, OUTPUT_FILE)
