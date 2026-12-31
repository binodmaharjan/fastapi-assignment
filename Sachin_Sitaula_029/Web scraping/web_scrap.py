import os
from bs4 import BeautifulSoup
import pandas as pd
import requests

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


df_rows = []

def scrape_book(book_url):
    response = requests.get(book_url)
    soup = BeautifulSoup(response.text, "html.parser")

    container = soup.find("div", class_="container-fluid page")
    article = container.find("article", class_="product_page")

    title = article.find("h1").text.strip()
    price = float(
        soup.find("p", class_="price_color")
        .text.replace("£", "")
        .replace(",", "")
        .replace("Â", "")
        .strip()
    )

    p_tags = article.find_all("p") if article else []
    desc_p = max(p_tags, key=lambda p: len(p.get_text(strip=True)), default=None)
    description = desc_p.get_text(strip=True) if desc_p else None

    upc = article.find("table", class_="table table-striped").find("td").text.strip()
    image = os.path.basename(
        article.find("div", class_="carousel-inner").find("img").get("src")
    )

    rating = None
    rating_classes = (
        article.find("div", class_="product_main").find_all("p")[2].get("class", [])
    )
    for r in rating_classes:
        if r in RATING_MAP:
            rating = RATING_MAP[r]
            break

    return {
        "Title": title,
        "Price": price,
        "Rating": rating,
        "UPC": upc,
        "Image": image,
        "Description": description,
    }

def get_href(page_url):
    response = requests.get(page_url)
    soup = BeautifulSoup(response.text, "html.parser")
    container = soup.find("div", class_="container-fluid page")
    div_tags = container.find_all('div', class_='image_container')
    hrefs = [
        d.find('a').get('href')
        for d in div_tags
    ]

    return hrefs


for id in range(1,6):
    base_url = f"https://books.toscrape.com/catalogue/page-{id}.html"
    hrefs = get_href(base_url)
    book_urls = [f"https://books.toscrape.com/catalogue/{href}" for href in hrefs]
    for book_page in book_urls:
        book_dict = scrape_book(book_page)
        df_rows.append(book_dict)


df = pd.DataFrame(df_rows)

print(df.head(10))
print(df.sample(10))

# Save to CSV
df.to_csv("books.csv", index=False)

# Save to Excel (.xlsx)
df.to_excel("books.xlsx", index=False)
