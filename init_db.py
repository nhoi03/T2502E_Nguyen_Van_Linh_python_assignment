import mysql.connector


HOST = "127.0.0.1"
USER = "root"
PASSWORD = ""  # sửa nếu có password


def create_database():
    conn = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD
    )

    cursor = conn.cursor()

    cursor.execute("""
        CREATE DATABASE IF NOT EXISTS news_management
        CHARACTER SET utf8mb4
        COLLATE utf8mb4_unicode_ci
    """)

    print("✓ Database news_management đã được tạo.")

    cursor.close()
    conn.close()


def create_tables():
    conn = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database="news_management"
    )

    cursor = conn.cursor()

    # Categories
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INT AUTO_INCREMENT PRIMARY KEY,
            category_name VARCHAR(100) NOT NULL UNIQUE
        )
    """)

    # Sources
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sources (
            id INT AUTO_INCREMENT PRIMARY KEY,
            source_name VARCHAR(100) NOT NULL,
            url VARCHAR(255) NOT NULL,
            category_id INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (category_id)
            REFERENCES categories(id)
            ON DELETE CASCADE
        )
    """)

    # Articles
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INT AUTO_INCREMENT PRIMARY KEY,

            source_id INT NOT NULL,
            category_id INT NOT NULL,

            title VARCHAR(500) NOT NULL,

            url VARCHAR(500) NOT NULL UNIQUE,

            summary TEXT NULL,
            content LONGTEXT NULL,

            status TINYINT DEFAULT 0,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (source_id)
            REFERENCES sources(id)
            ON DELETE CASCADE,

            FOREIGN KEY (category_id)
            REFERENCES categories(id)
            ON DELETE CASCADE
        )
    """)

    conn.commit()

    print("✓ Đã tạo bảng.")

    cursor.close()
    conn.close()


def seed_categories():
    conn = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database="news_management"
    )

    cursor = conn.cursor()

    categories = [
        ("Công nghệ",),
        ("Kinh doanh",),
        ("Thể thao",),
        ("Giáo dục",),
        ("Giải trí",)
    ]

    cursor.executemany("""
        INSERT IGNORE INTO categories(category_name)
        VALUES(%s)
    """, categories)

    conn.commit()

    print("✓ Đã seed categories.")

    cursor.close()
    conn.close()


def seed_sources():
    conn = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database="news_management"
    )

    cursor = conn.cursor()

    sources = [
        (
            "VnExpress Công nghệ",
            "https://vnexpress.net/so-hoa",
            1
        ),
        (
            "Tuổi Trẻ Công nghệ",
            "https://tuoitre.vn/cong-nghe.htm",
            1
        ),
        (
            "VnExpress Kinh doanh",
            "https://vnexpress.net/kinh-doanh",
            2
        )
    ]

    cursor.executemany("""
        INSERT INTO sources(
            source_name,
            url,
            category_id
        )
        SELECT * FROM (
            SELECT %s,%s,%s
        ) AS tmp
        WHERE NOT EXISTS (
            SELECT 1
            FROM sources
            WHERE url = %s
        )
    """, [
        (
            s[0],
            s[1],
            s[2],
            s[1]
        )
        for s in sources
    ])

    conn.commit()

    print("✓ Đã seed sources.")

    cursor.close()
    conn.close()


def reset_database():
    conn = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database="news_management"
    )

    cursor = conn.cursor()

    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

    cursor.execute("TRUNCATE TABLE articles")
    cursor.execute("TRUNCATE TABLE sources")

    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

    conn.commit()

    print("✓ Reset dữ liệu thành công.")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    print("\n TẠO DATABASE \n")

    create_database()
    create_tables()
    seed_categories()
    seed_sources()

    print("\nsẵn sàng.\n")