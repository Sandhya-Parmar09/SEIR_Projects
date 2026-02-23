# Write a python program that takes a URL on the command line, fetches the page, and outputs (one per line)
# Page Title (without any HTML tags)
# Page Body (just the text, without any html tags)
# All the URLs that the page points/links to                
# first explain this question clearly what it wants to do then explain it code line by line and also why we are doing this 


import sys
import requests
from bs4 import BeautifulSoup


if len(sys.argv) != 2:
    print("URL is not found")
    sys.exit()


URL = sys.argv[1]
hdrs = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

try:
    req = requests.get(URL, headers=hdrs)
except:
    print("Error in fetching the page")
    sys.exit()


if req.status_code != 200:
    print("Failed to load page")
    sys.exit()


html_content = req.text
B_soup = BeautifulSoup(html_content, "html.parser")


title = "No title"
if B_soup.title:
    title = B_soup.title.text.strip()
print("TITLE")
print(title)


print("\n BODY TEXT")
if B_soup.body:
    print(B_soup.body.get_text())
else:
    print("No body")


print("\n LINKS")
links = B_soup.find_all("a")
for link in links:
    if link.get("href"):
        href = link.get("href")
        if href.startswith("http"):
            print(href)
        elif href.startswith("/"):
            print(URL + href)