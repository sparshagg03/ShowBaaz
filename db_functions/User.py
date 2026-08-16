import sqlite3
from db.connection import DatabaseConnection
from models.user import User
from logger.logger import app_logger

class UserDB:
    def __init__(self):
        self.db=DatabaseConnection()
        self.conn=self.db.get_connection()

    def create_user(self,user):
        try:
            cursor = self.conn.cursor()
            params=(user.username,user.password)
            query="insert into users(username,password) values (?,?)"
            cursor.execute(query,params)
            self.conn.commit()
            app_logger.info(f"User {user.username} created successfully")
            return cursor.lastrowid
        except sqlite3.Error as error:
            app_logger.error(f"Failed: {error}")
            raise

    def get_user_by_username(self,username):
        try:
            cursor = self.conn.cursor()
            query = "select user_id,username,password from users where username=?"
            params = (username,)
            cursor.execute(query, params)
            row = cursor.fetchone()
            if row:
                app_logger.info(f"User {username} found successfully")
                return User(*row)
            else:
                app_logger.warning(f"User {username} not found")
                return None
        except sqlite3.Error as error:
            app_logger.error(f"Failed: {error}")
            raise

    def get_user_by_user_id(self,user_id):
        try:
            cursor = self.conn.cursor()
            query="select user_id,username,password from users where user_id=?"
            params=(user_id,)
            cursor.execute(query,params)
            row=cursor.fetchone()
            if row:
                app_logger.info(f"User {user_id} found successfully")
                return User(*row)
            else:
                app_logger.warning(f"User {user_id} not found")
                return None
        except sqlite3.Error as error:
            app_logger.error(f"Failed: {error}")
            raise