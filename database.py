import sqlite3
from datetime import datetime


class DatabaseMenager:
    def __init__(self, db_name = 'prices.db'):
        self.db_name = db_name
        self.create_table()

    def get_connect(self):
        return sqlite3.connect(self.db_name)

    def create_table(self):

        query = '''
                    CREATE TABLE IF NOT EXISTS price_history (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        product_name TEXT NOT NULL,
                        price REAL NOT NULL,
                        shop TEXT NOT NULL,
                        url TEXT NOT NULL,
                        created_at TEXT NOT NULL
                    )
                '''

        with self.get_connect() as conn:
            cursor = conn.cursor()
            cursor.execute(query)

    def save_price(self, product_data: dict) -> bool:

        if not product_data:
            print(f"Nie ma danych do zapisania")
            return False

        query = '''
                    INSERT INTO price_history (product_name, price, shop, url, created_at)
                    VALUES (?, ?, ?, ?, ?)
                '''

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        try:
            with self.get_connect() as conn:
                cursor = conn.cursor()
                cursor.execute(query, (
                               product_data['name'],
                               product_data['price'],
                               product_data['page'],
                               product_data['url'],
                               now
                               ))
                print(f"Udało się zapisać dane!")
                return True

        except sqlite3.Error as e:
            print(f"Nie udało się zapisać danych: {e}")
            return False

    def get_price_history(self, product_name: str) -> list:
        query = '''
                    SELECT price, shop, created_at 
                    FROM price_history 
                    WHERE product_name LIKE ? 
                    ORDER BY created_at DESC
                '''
        with self.get_connect() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (f"%{product_name}%", ))
            return cursor.fetchall()

    def get_lowest_price_ever(self, product_name: str) -> float:
        query = '''
                    SELECT min(price)
                    FROM price_history 
                    WHERE product_name LIKE ?
                '''
        with self.get_connect() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (f"%{product_name}%",))
            return cursor.fetchone()[0]