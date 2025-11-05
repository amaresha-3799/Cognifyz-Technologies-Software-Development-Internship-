import requests
from bs4 import BeautifulSoup

url = input("Enter a website URL (e.g. https://quotes.toscrape.com): ")
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

print("\n--- Extracted Quotes ---\n")
for quote in soup.find_all("span", class_="text"):
    print(quote.get_text())
