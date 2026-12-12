import os
import json
import base64
import urllib.request
import xml.etree.ElementTree as ET

WP_URL = os.environ.get("WP_URL", "").rstrip("/")
WP_USER = os.environ.get("WP_USER", "")
WP_PASS = os.environ.get("WP_APP_PASSWORD", "")

def get_news():
    url = "https://news.google.com/rss/search?q=Movie%20News%20Bollywood&hl=en-IN&gl=IN&ceid=IN:en"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read()
    root = ET.fromstring(data)
    items = []
    for item in root.findall(".//item"):
        title = item.findtext("title", "")
        link = item.findtext("link", "")
        desc = item.findtext("description", "")
        if title and link:
            items.append({"title": title, "link": link, "desc": desc})
    return items[:1]

def post_to_wp(title, content):
    api = WP_URL + "/wp-json/wp/v2/posts"
    creds = base64.b64encode(f"{WP_USER}:{WP_PASS}".encode()).decode()
    payload = json.dumps({
        "title": title,
        "content": content,
        "status": "publish"
    }).encode()
    req = urllib.request.Request(api, data=payload, headers={
        "Authorization": "Basic " + creds,
        "Content-Type": "application/json"
    }, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        print("Posted:", r.status)

news = get_news()
print("Found:", len(news))
for n in news:
    content = f"<p>{n['desc']}</p><p><a href='{n['link']}'>Source</a></p>"
    post_to_wp(n["title"], content)
