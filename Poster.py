import feedparser, smtplib, os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formatdate

GMAIL = "muzairshafaullah@gmail.com"
WP_EMAIL = "vaja110tiju@post.wordpress.com"
APP_PASS = os.environ.get("GMAIL_APP_PASS")

FEEDS = [
    "https://www.bollywoodhungama.com/feed/",
    "https://www.pinkvilla.com/feed",
    "https://timesofindia.indiatimes.com/rssfeed/471914751.cms",
]

seen = set()
for url in FEEDS:
    try:
        d = feedparser.parse(url)
        for e in d.entries[:3]:
            title = e.title
            link = e.link
            desc = getattr(e, 'summary', '')[:800]
            if title in seen:
                continue
            seen.add(title)

            msg = MIMEMultipart()
            msg['From'] = GMAIL
            msg['To'] = WP_EMAIL
            msg['Subject'] = title
            msg['Date'] = formatdate(localtime=True)
            body = f"<h2>{title}</h2><p>{desc}</p><p><a href='{link}'>Read Full News</a></p><p>Source: {link}</p>"
            msg.attach(MIMEText(body, 'html'))

            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.starttls()
            s.login(GMAIL, APP_PASS)
            s.send_message(msg)
            s.quit()
            print("Posted:", title)
    except Exception as ex:
        print("Error:", ex)
