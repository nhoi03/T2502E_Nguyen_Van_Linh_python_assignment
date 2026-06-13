import schedule
import time
from crawler import crawl_links, crawl_article_details


scheduler_running = False


def run_scheduler():
    global scheduler_running
    scheduler_running = True

    schedule.clear()

    schedule.every().day.at("08:00").do(crawl_links)
    schedule.every(30).minutes.do(crawl_article_details)

    print("Cronjob đã bật.")
    print("Cronjob 1: Lấy link lúc 08:00 mỗi ngày.")
    print("Cronjob 2: Lấy nội dung mỗi 30 phút.")

    while scheduler_running:
        schedule.run_pending()
        time.sleep(1)


def stop_scheduler():
    global scheduler_running
    scheduler_running = False
    schedule.clear()
    print("Cronjob đã tắt.")


def run_manual_links():
    crawl_links()


def run_manual_details():
    crawl_article_details()