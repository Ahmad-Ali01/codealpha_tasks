"""CodeAlpha Task 1: scrape book data with Requests and BeautifulSoup."""

from pathlib import Path
from urllib.parse import urljoin
import re
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
OUTPUT_FILE = Path(__file__).parent / "data" / "books.csv"
RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def scrape_books() -> pd.DataFrame:
    """Scrape title, price, rating, availability and URL for every book."""
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0 (CodeAlpha Data Analytics project)"})
    records = []
    page_url = BASE_URL

    while page_url:
        response = session.get(page_url, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        for book in soup.select("article.product_pod"):
            title_link = book.select_one("h3 a")
            price_text = book.select_one(".price_color").get_text(strip=True)
            rating_classes = book.select_one(".star-rating")["class"]
            rating_word = next((item for item in rating_classes if item in RATING_WORDS), None)

            records.append(
                {
                    "title": title_link["title"].strip(),
                    "price_gbp": float(re.sub(r"[^0-9.]", "", price_text)),
                    "rating": RATING_WORDS.get(rating_word),
                    "availability": book.select_one(".availability").get_text(" ", strip=True),
                    "product_url": urljoin(page_url, title_link["href"]),
                }
            )

        next_link = soup.select_one("li.next a")
        page_url = urljoin(page_url, next_link["href"]) if next_link else None
        time.sleep(0.15)  # Be polite to the practice website.

    books = pd.DataFrame(records).drop_duplicates(subset=["title", "product_url"])
    return books.reset_index(drop=True)


if __name__ == "__main__":
    books_df = scrape_books()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    books_df.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved {len(books_df)} books to {OUTPUT_FILE}")
    print(books_df.head())
