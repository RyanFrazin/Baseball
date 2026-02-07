from bs4 import BeautifulSoup, Comment
import requests

print("Welcome to Baseball Reference Scraper")

url = "https://www.baseball-reference.com/teams/"
r = requests.get(url)
soup = BeautifulSoup(r.content, "html.parser")

new_soup = ""
for c in soup.find_all(string=Comment):
    if "<table" in c:

        new_soup += c

new_soup = BeautifulSoup(new_soup, "html.parser")
links = new_soup.find_all(attrs={"data-stat": "franchise_name"})

for link in links:
    print(link)