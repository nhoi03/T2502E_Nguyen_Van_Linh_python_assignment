import requests
from bs4 import BeautifulSoup
from db import get_connection

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def fetch_html(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Lỗi khi truy cập {url}: {e}")
        return None


def crawl_links():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM sources")
    sources = cursor.fetchall()

    for source in sources:
        print(f"Đang lấy link từ: {source['source_name']}")

        html = fetch_html(source["url"])
        if not html:
            continue

        soup = BeautifulSoup(html, "html.parser")

        links = soup.find_all("a")

        count = 0

        for a in links:
            title = a.get_text(strip=True)
            href = a.get("href")

            if not title or not href:
                continue

            if len(title) < 20:
                continue

            if href.startswith("/"):
                href = source["url"].rstrip("/") + href

            if not href.startswith("http"):
                continue

            try:
                cursor.execute("""
                    INSERT IGNORE INTO articles
                    (source_id, category_id, title, url, status)
                    VALUES (%s, %s, %s, %s, 0)
                """, (
                    source["id"],
                    source["category_id"],
                    title,
                    href
                ))

                if cursor.rowcount > 0:
                    count += 1

            except Exception as e:
                print("Lỗi lưu article:", e)

        conn.commit()
        print(f"Đã lấy {count} link mới.")

    cursor.close()
    conn.close()


def crawl_article_details():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM articles
        WHERE status = 0
        LIMIT 20
    """)

    articles = cursor.fetchall()

    for article in articles:
        print(f"Đang lấy nội dung: {article['title']}")

        html = fetch_html(article["url"])
        if not html:
            continue

        soup = BeautifulSoup(html, "html.parser")

        paragraphs = soup.find_all("p")
        content = "\n".join(
            p.get_text(strip=True)
            for p in paragraphs
            if len(p.get_text(strip=True)) > 30
        )

        if not content:
            print("Không lấy được nội dung.")
            continue

        summary = content[:300] + "..."

        cursor.execute("""
            UPDATE articles
            SET summary = %s,
                content = %s,
                status = 1
            WHERE id = %s
        """, (
            summary,
            content,
            article["id"]
        ))

        conn.commit()

    cursor.close()
    conn.close()