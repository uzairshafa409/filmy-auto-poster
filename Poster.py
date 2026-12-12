
import feedparser, smtplib, os, time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

WP_EMAIL = "uzajr101tjd@post.wordpress.com"
BLOGGER_EMAIL = "uzairsha409.filmymaza2026@blogger.com"
GMAIL_USER = os.environ.get("GMAIL_USER")
GMAIL_PASS = os.environ.get("GMAIL_PASS")

TOPICS = [
    {"name": "Current Story", "feed": "https://news.google.com/rss/search?q=breaking+news+India&hl=en-IN&gl=IN&ceid=IN:en"},
    {"name": "Bollywood", "feed": "https://news.google.com/rss/search?q=bollywood+news&hl=en-IN&gl=IN&ceid=IN:en"},
    {"name": "Fashion", "feed": "https://news.google.com/rss/search?q=fashion+news+India&hl=en-IN&gl=IN&ceid=IN:en"},
    {"name": "Hot Topic", "feed": "https://news.google.com/rss/search?q=trending+news+India&hl=en-IN&gl=IN&ceid=IN:en"},
]

hour = datetime.now().hour
topic = TOPICS[(hour // 3) % len(TOPICS)]
print(f"Topic: {topic['name']}")

feed = feedparser.parse(topic['feed'])
if not feed.entries:
    print("No news")
    exit()

entry = feed.entries[0]
title = f"{topic['name']}: {entry.title}"
content = f"<h2>{title}</h2><p>{entry.get('summary','')[:500]}</p><p><a href='{entry.link}'>Read Full Article</a></p>"

for to_email in [WP_EMAIL, BLOGGER_EMAIL]:
    msg = MIMEMultipart()
    msg['Subject'] = title
    msg['From'] = GMAIL_USER
    msg['To'] = to_email
    msg.attach(MIMEText(content, 'html'))
    s = smtplib.SMTP("smtp.gmail.com", 587)
s.starttls()
s.login(GMAIL_USER, GMAIL_PASS)
s.sendmail(GMAIL_USER, to_email, msg.as_string())
s.quit()
print("Sent to", to_email)
