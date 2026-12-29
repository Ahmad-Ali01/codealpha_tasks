# Task 1: Web Scraping

This project uses **Python, Requests and BeautifulSoup** to extract book data from the public practice website [Books to Scrape](https://books.toscrape.com/).

For every book, the scraper collects:

- Title
- Price in GBP
- Star rating
- Availability
- Product URL

The script follows all 50 catalogue pages, cleans the extracted values and saves the custom dataset to `data/books.csv`.
