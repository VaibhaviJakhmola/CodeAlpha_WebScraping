import requests
from bs4 import BeautifulSoup
import pandas as pd

quotes_data = []

# Loop through multiple pages
for page in range(1, 6):   # 5 pages scrape karega
    url = f"http://quotes.toscrape.com/page/{page}/"
    print(f"Scraping Page {page}...")

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text
        tags = [tag.text for tag in quote.find_all("a", class_="tag")]

        quotes_data.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tags)
        })

# Convert to DataFrame
df = pd.DataFrame(quotes_data)

# Save CSV
df.to_csv("quotes_dataset.csv", index=False)

print("✅ Multi-page dataset created successfully!")