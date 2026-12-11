
import feedparser
import smtplib
import time
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

RSS_FEEDS = [
    "https://www.filmymaza.com/feed/",
    "https://www.bollywoodhungama.com/rss/news",
]

WP_EMAIL = "vaja110tiju@post.wordpress.com"
BLOGGER_EMAIL = "muzairshafaullah.filmymaza2026@blogger.com"
EMAIL_USER = os.environ.get("EMAIL_USER")
EMAIL_PASS = os.environ.get("EMAIL_PASS")

posted = set()
if os.path.exists("posted.txt"):
    with open("posted.txt") as f:
        posted = set(f.read().splitlines())

while True:
    for feed_url in RSS_FEEDS:
        feed = feedparser.parse(feed_url)
        for e in feed.entries:
            title = e.get("title", "")
            link = e.get("link", "")
            if not title or link in posted:
                continue
            desc = e.get("summary", "")[:500]
            img_url = ""
            if "media_thumbnail" in e and e.media_thumbnail:
                img_url = e.media_thumbnail[0].get("url", "")
            elif "media_content" in e and e.media_content:
                img_url = e.media_content[0].get("url", "")
            img_tag = f"<img src='{img_url}' style='width:100%'/><br/>" if img_url else ""
            body = f"<h2>{title}</h2>{img_tag}<p>{desc}</p><p><a href='{link}'>Read Full Article</a></p>"
            msg = MIMEMultipart("alternative")
            msg['Subject'] = title
            msg['From'] = EMAIL_USER
            msg['To'] = WP_EMAIL + ", " + BLOGGER_EMAIL
            msg.attach(MIMEText(body, "html"))
            try:
                s = smtplib.SMTP("smtp.gmail.com", 587)
                s.starttls()
                s.login(EMAIL_USER, EMAIL_PASS)
                s.send_message(msg)
                s.quit()
                print("Posted:", title)
                with open("posted.txt", "a") as f:
                    f.write(link + "\n")
                posted.add(link)
            except Exception as ex:
                print("Error:", ex)
    print("Waiting 10 min...")
    time.sleep(600)
