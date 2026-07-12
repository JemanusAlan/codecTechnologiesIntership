import requests
from bs4 import BeautifulSoup

from database import create_table, save_quote


def scrape_website():
    url = "https://quotes.toscrape.com/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.select(".quote")

    create_table()

    for quote in quotes:
        text = quote.select_one(".text").text
        author = quote.select_one(".author").text

        save_quote(text, author)

    print("Scraping completed!")