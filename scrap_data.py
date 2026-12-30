import requests
from bs4 import BeautifulSoup

DOMAIN = "https://www.oxfordlearnersdictionaries.com"

url = f"{DOMAIN}/wordlists/oxford3000-5000"
r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
r.raise_for_status()

soup = BeautifulSoup(r.text, "html.parser")

ul = soup.find('ul', class_ = "top-g")
first_li = ul.find_all('li')[0]
# print(first_li.prettify())

word = first_li.get("data-hw")
word_tag = first_li.get("data-ox3000")
word_type = first_li.find('span', class_ = "pos").getText()
word_link = first_li.find('a').get("href")
temp_url = f"{DOMAIN}{word_link}"
word_r = requests.get(temp_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
word_r.raise_for_status()

temp_soup = BeautifulSoup(word_r.text, "html.parser")

ol = temp_soup.find("ol", class_="senses_multiple")
fst_li = ol.find_all('li')[0]
word_def = fst_li.find("span", class_="def").getText()
fst_li_ul = fst_li.find("ul", class_="examples")
fst_li_ul_first_li = fst_li_ul.find_all('li')[0]
examples = []
examples.append(fst_li_ul_first_li.find("span", class_="x").getText())

print(word_def)
print(examples)


