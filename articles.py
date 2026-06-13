from db import get_connection


def view_articles():
    page = 1
    limit = 10

    while True:
        offset = (page - 1) * limit

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT a.id, a.title, a.url, a.status, c.category_name, s.source_name
            FROM articles a
            JOIN categories c ON a.category_id = c.id
            JOIN sources s ON a.source_id = s.id
            ORDER BY a.created_at DESC
            LIMIT %s OFFSET %s
        """, (limit, offset))

        articles = cursor.fetchall()

        print(f"\n===== DANH SÁCH TIN TỨC - TRANG {page} =====")

        if not articles:
            print("Không có dữ liệu.")
        else:
            for a in articles:
                status_text = "Đã lấy nội dung" if a[3] == 1 else "Mới lấy link"
                print(f"""
ID: {a[0]}
Tiêu đề: {a[1]}
Nguồn: {a[5]}
Danh mục: {a[4]}
Trạng thái: {status_text}
URL: {a[2]}
-----------------------------
""")

        cursor.close()
        conn.close()

        action = input("N: Next | P: Previous | Q: Quit: ").lower()

        if action == "n":
            page += 1
        elif action == "p":
            if page > 1:
                page -= 1
        elif action == "q":
            break
        else:
            print("Lựa chọn không hợp lệ.")