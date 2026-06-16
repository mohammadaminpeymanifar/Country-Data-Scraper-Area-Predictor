import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.scrapethissite.com/pages/simple/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

countries = []

for country in soup.select(".country"):
    name = country.select_one(".country-name").text.strip()
    capital = country.select_one(".country-capital").text.strip()
    population = country.select_one(".country-population").text.strip()
    area = country.select_one(".country-area").text.strip()

    countries.append({
        "country": name,
        "capital": capital,
        "population": int(population),
        "area": float(area)
    })

df = pd.DataFrame(countries)

print(df.head())

# ذخیره برای مرحله بعد
df.to_csv("countries.csv", index=False)