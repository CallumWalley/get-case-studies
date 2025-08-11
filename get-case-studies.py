import requests
from bs4 import BeautifulSoup
import time
import json

base_url = "https://www.nesi.org.nz/case-studies?page={}"
all_articles = []

for page in range(0, 99):  # pages 0 to 99 inclusive
    url = base_url.format(page)
    print(f"Fetching: {url}")
    list_response = requests.get(url)
    if list_response.status_code != 200:
        print(f"Failed to fetch page {page} (status {list_response.status_code})")
        break

    soup1 = BeautifulSoup(list_response.text, "html.parser")
    articles_div = soup1.find("div", class_="articles")
    if articles_div:
        for h2 in articles_div.find_all("h2"):
            try:
                a = h2.find("a", href=True)
                if a:
                    link = a["href"]
                    if not link.startswith("http"):
                        link = "https://www.nesi.org.nz" + link

                    article_response = requests.get(link)
                    if article_response.status_code != 200:
                        print(f"Failed to fetch article {link} (status {article_response.status_code})")
                        break
                    print(f"    Reading article {link}")
                    soup2 = BeautifulSoup(article_response.text, "html.parser")
                    content = soup2.find("div", class_="content")
                    #content.decompose()
                    #.decompose()
                    all_articles.append(content.prettify())
                    # name = soup2.find("div", class_="intro-text").find("h1").text if soup2.find("div", class_="intro-text") else ""
                    # image_tag = soup2.find("div", class_="intro")
                    # image = image_tag.find("img")["src"] if image_tag and image_tag.find("img") else ""
                    # content_div = soup2.find("div", class_="content")
                    # content = content_div.get_text(strip=True) if content_div else ""
                    # all_articles.append({"name": name, "image": image, "content": content})
            except Exception as e:
                print(f"Failed to fetch article {link} {e})")
    with open("all_articles.txt", "w", encoding="utf-8") as f:
        for article in all_articles:
            f.write(article)
    time.sleep(0.1)





    