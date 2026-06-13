from db import get_connection


def show_categories():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, category_name FROM categories")
    categories = cursor.fetchall()

    print("\nDanh mục:")
    for c in categories:
        print(f"{c[0]}. {c[1]}")

    cursor.close()
    conn.close()


def list_sources():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT s.id, s.source_name, s.url, c.category_name
        FROM sources s
        JOIN categories c ON s.category_id = c.id
        ORDER BY s.id DESC
    """)

    sources = cursor.fetchall()

    print("\n===== DANH SÁCH NGUỒN TIN =====")
    for s in sources:
        print(f"ID: {s[0]} | {s[1]} | {s[2]} | {s[3]}")

    cursor.close()
    conn.close()


def add_source():
    source_name = input("Nhập tên nguồn tin: ")
    url = input("Nhập URL: ")

    show_categories()
    category_id = input("Chọn category_id: ")

    if not source_name or not url or not category_id.isdigit():
        print("Dữ liệu không hợp lệ.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO sources (source_name, url, category_id)
            VALUES (%s, %s, %s)
        """, (source_name, url, int(category_id)))

        conn.commit()
        print("Thêm nguồn tin thành công.")

    except Exception as e:
        print("Lỗi:", e)

    cursor.close()
    conn.close()


def update_source():
    list_sources()

    source_id = input("Nhập ID nguồn cần sửa: ")
    source_name = input("Tên mới: ")
    url = input("URL mới: ")

    show_categories()
    category_id = input("Category ID mới: ")

    if not source_id.isdigit() or not category_id.isdigit():
        print("ID không hợp lệ.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE sources
        SET source_name = %s,
            url = %s,
            category_id = %s
        WHERE id = %s
    """, (
        source_name,
        url,
        int(category_id),
        int(source_id)
    ))

    conn.commit()

    print("Cập nhật thành công.")

    cursor.close()
    conn.close()


def delete_source():
    list_sources()

    source_id = input("Nhập ID nguồn cần xóa: ")

    if not source_id.isdigit():
        print("ID không hợp lệ.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM sources WHERE id = %s", (int(source_id),))
    conn.commit()

    print("Xóa thành công.")

    cursor.close()
    conn.close()


def source_menu():
    while True:
        print("""
===== QUẢN LÝ NGUỒN TIN =====
1. Xem danh sách
2. Thêm nguồn tin
3. Sửa nguồn tin
4. Xóa nguồn tin
0. Quay lại
""")

        choice = input("Chọn: ")

        if choice == "1":
            list_sources()
        elif choice == "2":
            add_source()
        elif choice == "3":
            update_source()
        elif choice == "4":
            delete_source()
        elif choice == "0":
            break
        else:
            print("Lựa chọn không hợp lệ.")