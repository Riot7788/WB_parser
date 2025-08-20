import requests
from bs4 import BeautifulSoup


url = "https://www.wildberries.by"

headers = {
        'Accept': '*/*',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
    }

req = requests.get(url, headers=headers)
src = req.text


with open('index.html', 'w', encoding="utf-8") as file:
    file.write(src)


# Открытие 1 вложенности
with open('index.html', encoding="utf-8") as file:
    src = file.read()

soup = BeautifulSoup(src, "lxml")
product_cat = soup.find_all(class_="menu-burger__main-list-item")

base_url = "https://www.wildberries.by"

for item in product_cat:
    category_id = item.get("data-menu-id")
    category_name = item.find("a").text.strip()
    category_url = item.find("a").get("href")
    print(f"ID:{category_id}, {category_name}, {base_url + category_url}")

