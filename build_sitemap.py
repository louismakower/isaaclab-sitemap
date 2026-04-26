import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urldefrag
import time

BASE_URL = "https://isaac-sim.github.io/IsaacLab/main/"
visited = set()
to_visit = [BASE_URL]

def clean_url(url):
    url, _ = urldefrag(url)  # remove #fragment
    if url.endswith("/"):
        url += "index.html"
    return url

def is_valid(url):
    parsed = urlparse(url)
    return (
        parsed.netloc == "isaac-sim.github.io" and
        "/IsaacLab/main/" in url and
        url.endswith(".html")
    )

while to_visit:
    url = clean_url(to_visit.pop())
    if url in visited:
        continue

    print("Crawling:", url)
    visited.add(url)

    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")

        for link in soup.find_all("a", href=True):
            full_url = clean_url(urljoin(url, link["href"]))

            if is_valid(full_url) and full_url not in visited:
                to_visit.append(full_url)

        time.sleep(0.2)
    except:
        pass

# Write sitemap.xml
with open("sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')

    for url in sorted(visited):
        if url.endswith(".html"):
            f.write("  <url>\n")
            f.write(f"    <loc>{url}</loc>\n")
            f.write("  </url>\n")

    f.write("</urlset>\n")

print(f"Done! {len(visited)} pages found.")