
import requests
import json
import time
from bs4 import BeautifulSoup
from collections import Counter

# Website for practicing web scraping
BASE_URL = "https://quotes.toscrape.com/"

HEADERS = {
    "User-Agent": "StudentLearningProject/1.0"
}


# Function to collect quotes
def scrape_quotes():

    url = BASE_URL
    quotes = []

    while url:

        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            quote_items = soup.select("div.quote")

            for item in quote_items:

                text = item.select_one("span.text")
                author = item.select_one("small.author")

                if text and author:

                    tags = [
                        tag.get_text(strip=True)
                        for tag in item.select("a.tag")
                    ]

                    quote_data = {
                        "quote": text.get_text(strip=True),
                        "author": author.get_text(strip=True),
                        "tags": tags
                    }

                    quotes.append(quote_data)

            # Find next page
            next_page = soup.select_one("li.next a")

            if next_page:
                url = BASE_URL.rstrip("/") + next_page["href"]
            else:
                url = None

            # Wait politely before next request
            if url:
                time.sleep(1)

        except requests.exceptions.RequestException as error:
            print("Website connection error:", error)
            break

    return quotes


# Save quotes into JSON
def save_json(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:

        json.dump(
            quotes,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Quotes saved to quotes.json")


# Save quotes into text file
def save_text(quotes):

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for item in quotes:

            file.write("Quote: " + item["quote"] + "\n")
            file.write("Author: " + item["author"] + "\n")
            file.write("Tags: " + ", ".join(item["tags"]) + "\n")
            file.write("-" * 50 + "\n")

    print("Quotes saved to quotes.txt")


# Display summary
def show_summary(quotes):

    if not quotes:
        print("No quotes collected.")
        return

    authors = Counter(
        item["author"] for item in quotes
    )

    all_tags = []

    for item in quotes:
        all_tags.extend(item["tags"])

    tag_counts = Counter(all_tags)

    print("\n--- SCRAPING SUMMARY ---")

    print("Total quotes:", len(quotes))

    print("Most quoted author:",
          authors.most_common(1)[0][0])

    if tag_counts:
        print("Most common tag:",
              tag_counts.most_common(1)[0][0])


# Main program
def main():

    print("==============================")
    print("   WEB SCRAPER PROJECT")
    print("==============================")

    print("Collecting quotes...")

    quotes = scrape_quotes()

    if quotes:

        save_json(quotes)
        save_text(quotes)
        show_summary(quotes)

    else:
        print("No data collected. Please try again.")


if __name__ == "__main__":
    main()
