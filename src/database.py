
import sqlite3
import pandas as pd
from datetime import datetime


class ShelfDatabase:

    def __init__(self, db_path="data/shelfsight.db"):

        self.db_path = db_path
        self.create_tables()

    def get_connection(self):

        return sqlite3.connect(self.db_path)

    def create_tables(self):

        connection = self.get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS inventory_history (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                timestamp TEXT,

                product TEXT,

                shelf_count INTEGER,

                reorder_level INTEGER,

                unit_price REAL,

                status TEXT,

                image_name TEXT
            )
        """)

        connection.commit()
        connection.close()

    def save_report(self, inventory_report, image_name):

        connection = self.get_connection()

        cursor = connection.cursor()

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        for _, item in inventory_report.iterrows():

            cursor.execute("""
                INSERT INTO inventory_history
                (
                    timestamp,
                    product,
                    shelf_count,
                    reorder_level,
                    unit_price,
                    status,
                    image_name
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                timestamp,
                item["Product"],
                int(item["Shelf Count"]),
                int(item["Reorder Level"]),
                float(item["Unit Price"]),
                item["Status"],
                image_name
            ))

        connection.commit()
        connection.close()

    def get_history(self):

        connection = self.get_connection()

        query = """
            SELECT
                timestamp AS Timestamp,
                product AS Product,
                shelf_count AS 'Shelf Count',
                reorder_level AS 'Reorder Level',
                unit_price AS 'Unit Price',
                status AS Status,
                image_name AS 'Image Name'
            FROM inventory_history
            ORDER BY id DESC
        """

        history = pd.read_sql_query(
            query,
            connection
        )

        connection.close()

        return history
