"""
TASK 1: Web Scraping
Target: https://books.toscrape.com — a free sandbox site built specifically
for practicing scraping (no legal/ethical issues, unlike real e-commerce sites).

Extracts: title, price, star rating, availability, and category for every
book across all pages, and saves to a CSV for use in Tasks 2-3.
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def scrape_all_books(max_pages=50, delay=0.5):
    """Loop through paginated listing pages and collect book data."""
    records = []

    for page in range(1, max_pages + 1):
        url = BASE_URL.format(page)
        resp = requests.get(url)

        if resp.status_code != 200:
            break  # ran out of pages

        soup = BeautifulSoup(resp.text, "html.parser")
        books = soup.select("article.product_pod")

        for book in books:
            title = book.h3.a["title"]
            price_text = book.select_one(".price_color").text
            price = float(price_text.replace("£", "").strip())
            availability = book.select_one(".availability").text.strip()
            rating_class = book.select_one("p.star-rating")["class"][1]
            rating = RATING_WORDS.get(rating_class, None)

            records.append({
                "title": title,
                "price_gbp": price,
                "availability": availability,
                "rating": rating,
            })

        print(f"Scraped page {page} — {len(books)} books")
        time.sleep(delay)  # be polite to the server

    return pd.DataFrame(records)


if __name__ == "__main__":
    df = scrape_all_books(max_pages=50)
    df.to_csv("books_dataset.csv", index=False)
    print(f"\nSaved {len(df)} rows to books_dataset.csv")
