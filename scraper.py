import requests
from bs4 import BeautifulSoup
import sys

def scrape_article(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h1")
    if title:
        print("\nTITLE:\n", title.get_text(strip=True))
    else:
        print("\nTITLE not found")

    print("\nCONTENT:\n")
    paragraphs = soup.find_all("p")
    found = False
    for p in paragraphs:
        text = p.get_text(strip=True)
        if len(text) > 50:
            found = True
            print(text)

    if not found:
        print("Article content not found (site may block scraping).")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scraper.py <article_url>")
    else:
        scrape_article(sys.argv[1])
