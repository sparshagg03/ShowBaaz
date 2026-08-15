import sqlite3
from logger.logger import app_logger

class DatabaseConnection:
    _instance=None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def get_connection(self):
        if not hasattr(self, 'connection'):
            self.connection=sqlite3.connect("db/ticket_booking.db")
            self.connection.execute("PRAGMA foreign_keys=ON")
        return self.connection

    def init_db(self):
        connection = self.get_connection()
        try:
            with open("db/schema.sql", "r") as file:
                schema = file.read()
            connection.executescript(schema)
            connection.commit()
        except sqlite3.Error as error:
            app_logger.error(f"Failed to initialize database: {error}")
            raise