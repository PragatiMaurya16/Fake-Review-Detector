import requests
from bs4 import BeautifulSoup

url = input("Enter product page URL: ")

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

reviews = soup.find_all("span")

print("Sample scraped text:\n")

for review in reviews[:10]:
    text = review.get_text(strip=True)

    if len(text) > 50:
        print(text)
        print("-" * 50)