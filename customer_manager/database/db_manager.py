# database/db_manager.py

import os
import sqlite3

from config import DB_PATH
from database.schema import CREATE_CUSTOMERS_TABLE


class DBManager:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        print("현재 사용 DB 경로:", self.db_path)
        self._ensure_data_folder()

    def _ensure_data_folder(self) -> None:
        data_folder = os.path.dirname(self.db_path)
        if data_folder and not os.path.exists(data_folder):
            os.makedirs(data_folder)

    def get_connection(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def initialize_database(self) -> None:
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(CREATE_CUSTOMERS_TABLE)
            conn.commit()