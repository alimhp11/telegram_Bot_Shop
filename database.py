import sqlite3

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("shop.db", check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER UNIQUE
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price INTEGER
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER,
            product_id INTEGER
        )
        """)
        self.conn.commit()

    def add_user(self, telegram_id):
        self.cursor.execute(
            "INSERT OR IGNORE INTO users (telegram_id) VALUES (?)",
            (telegram_id,)
        )
        self.conn.commit()

    def get_products(self):
        return self.cursor.execute("SELECT * FROM products").fetchall()

    def add_to_cart(self, telegram_id, product_id):
        self.cursor.execute(
            "INSERT INTO cart (telegram_id, product_id) VALUES (?, ?)",
            (telegram_id, product_id)
        )
        self.conn.commit()

    def get_cart(self, telegram_id):
        return self.cursor.execute("""
        SELECT products.name, products.price
        FROM cart
        JOIN products ON cart.product_id = products.id
        WHERE cart.telegram_id = ?
        """, (telegram_id,)).fetchall()
