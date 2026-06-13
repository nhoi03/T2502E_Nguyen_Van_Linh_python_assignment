import threading
from sources import source_menu
from articles import view_articles
from scheduler_job import (
    run_scheduler,
    stop_scheduler,
    run_manual_links,
    run_manual_details
)


scheduler_thread = None


def cronjob_menu():
    global scheduler_thread

    while True:
        print("""
===== ĐIỀU KHIỂN CRONJOB =====
1. Bật cronjob
2. Tắt cronjob
3. Chạy thủ công: Lấy danh sách link
4. Chạy thủ công: Lấy nội dung chi tiết
0. Quay lại
""")

        choice = input("Chọn: ")

        if choice == "1":
            if scheduler_thread is None or not scheduler_thread.is_alive():
                scheduler_thread = threading.Thread(target=run_scheduler)
                scheduler_thread.daemon = True
                scheduler_thread.start()
            else:
                print("Cronjob đang chạy.")

        elif choice == "2":
            stop_scheduler()

        elif choice == "3":
            run_manual_links()

        elif choice == "4":
            run_manual_details()

        elif choice == "0":
            break

        else:
            print("Lựa chọn không hợp lệ.")


def main():
    while True:
        print("""
========== NEWS MANAGEMENT ==========
1. Quản lý nguồn tin
2. Xem tin tức
3. Điều khiển Cronjob
0. Thoát
""")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            source_menu()
        elif choice == "2":
            view_articles()
        elif choice == "3":
            cronjob_menu()
        elif choice == "0":
            print("Tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()