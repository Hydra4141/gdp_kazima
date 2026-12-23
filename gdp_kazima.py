import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
    "Referer": "https://www.google.com/",
    "Connection": "keep-alive",
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

wikitables = soup.find_all("table", class_="wikitable")
print("Bulunan wikitable sayısı:", len(wikitables))

if wikitables:
    table = wikitables[0]

    titles = table.find_all("th")
    table_titles = [title.get_text().strip() for title in titles]

    for item in table_titles:
        print(item, end="  ")
    print()
    print("-" * 80)

    rows = table.find_all("tr")[1:]

    for row in rows:
        tds = row.find_all("td")
        table_row = [td.get_text().strip() for td in tds]

        if not table_row:
            continue

        result_row = ""
        for item in table_row:
            result_row += item + "  |  "
        print(result_row.rstrip("  |  "))