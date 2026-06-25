import requests
import csv
import os
from bs4 import BeautifulSoup
from datetime import datetime

response = requests.get("https://www.tgju.org")
soup = BeautifulSoup(response.text, "html.parser")

items = soup.find_all("li", id=lambda x: x and x.startswith("l-"))

file_exists = os.path.exists("currency.csv")

with open("currency.csv", "a", newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    if not file_exists:
        writer.writerow(["تاریخ", "نام ارز", "قیمت"])
    for item in items:
        name = item.find("h3")
        price = item.find("span", class_="info-price")
        if name and price:
            writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), name.text.strip(), price.text])