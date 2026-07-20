import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

# Base URLs
base_url = "https://www.w3schools.com/sql/"
start_url = urljoin(base_url, "default.asp")

# Step 1: Fetch the main SQL tutorial page
response = requests.get(start_url)
soup = BeautifulSoup(response.text, "html.parser")

# Step 2: Find the sidebar with tutorial links
sidebar = soup.find("div", id="leftmenuinnerinner")
links = sidebar.find_all("a", href=True)

# Step 3: Build full URLs and remove duplicates
tutorial_urls = list(dict.fromkeys([urljoin(base_url, link["href"]) for link in links]))

# Step 4: Scrape and write to Markdown
with open("sql_tutorial.md", "w", encoding="utf-8") as file:
    for url in tutorial_urls:
        try:
            print(f"Scraping: {url}")
            res = requests.get(url)
            res.raise_for_status()
            page = BeautifulSoup(res.text, "html.parser")

            title_tag = page.find("h1")
            title = title_tag.get_text(strip=True) if title_tag else "No Title"
            file.write(f"# {title}\n\n")

            content_div = page.find("div", id="main")
            if not content_div:
                print(f"⚠️ No content in {url}")
                continue

            for tag in content_div.find_all(['h2', 'p', 'li', 'pre', 'div', 'table']):
                text = tag.get_text(strip=True)

                if tag.name == 'h2':
                    file.write(f"## {text}\n\n")
                elif tag.name == 'li':
                    file.write(f"- {text}\n")
                elif tag.name == 'div' and 'w3-code' in tag.get("class", []):
                    code_text = tag.get_text()
                    file.write(f"```sql\n{code_text.strip()}\n```\n\n")
                elif tag.name == 'pre':
                    file.write(f"```\n{text}\n```\n\n")
                elif tag.name == 'table':
                    rows = tag.find_all("tr")
                    for i, row in enumerate(rows):
                        cols = [col.get_text(strip=True) for col in row.find_all(['th', 'td'])]
                        line = "| " + " | ".join(cols) + " |"
                        file.write(line + "\n")
                        if i == 0:
                            file.write("|" + " --- |" * len(cols) + "\n")
                    file.write("\n")
                else:
                    file.write(f"{text}\n\n")

            file.write("\n---\n\n")
            time.sleep(0.5)

        except Exception as e:
            print(f"❌ Error scraping {url}: {e}")
