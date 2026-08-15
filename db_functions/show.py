import sqlite3
from db.connection import DatabaseConnection
from models.show import Show
from models.seat import Seat
from logger.logger import app_logger


class ShowDB:
    def __init__(self):
        self.db=DatabaseConnection()
        self.conn=self.db.get_connection()

    def add_show(self,show):
        try:
            cursor=self.conn.cursor()
            query2="insert into shows(movie_event_id,venue_id,start_time,end_time) values (?,?,?,?)"
            params2=(show.movie_event_id,show.venue_id,show.start_time,show.end_time)
            cursor.execute(query2,params2)
            self.conn.commit()
            app_logger.info(f"Added show for {show.movie_event_id}")
            return cursor.lastrowid
        except sqlite3.Error as error:
            app_logger.error(f"Failed to add show for {show.movie_event_id}: {error}")
            raise

    def get_overlapping_show(self,show):
        try:
            cursor = self.conn.cursor()
            query = "select show_id,movie_event_id,venue_id,start_time,end_time from shows where venue_id=? and start_time<? and end_time>?"
            params = (show.venue_id, show.end_time, show.start_time)
            cursor.execute(query, params)
            row = cursor.fetchone()
            if row:
                app_logger.info(f"Show {show.movie_event_id} has overlapping")
                return Show(*row)
            else:
                app_logger.info(f"Show {show.movie_event_id} has no overlapping")
                return None
        except sqlite3.Error as error:
            app_logger.error(f"Failed: {error}")
            raise

    def get_shows_by_event_id_and_venue_id(self,movie_event_id,venue_id):
        try:
            cursor = self.conn.cursor()
            query="select show_id,movie_event_id,venue_id,start_time,end_time from shows where movie_event_id=? and venue_id=?"
            params = (movie_event_id,venue_id)
            cursor.execute(query,params)
            results=cursor.fetchall()
            if results:
                all_shows=[Show(*result) for result in results]
                app_logger.info(f"{movie_event_id} has {len(all_shows)} shows")
                return all_shows
            else:
                app_logger.info(f"{movie_event_id} has no shows")
                return []
        except sqlite3.Error as error:
            app_logger.error(f"Failed: {error}")
            raise

    def get_available_seats_by_show_id(self,show_id):
        try:
            #booked_seats=self.get_booked_seats_by_show_id(show_id)
            cursor = self.conn.cursor()
            query="select s.seat_id,s.seat_number,s.venue_id,s.category from seats s,shows sh where s.venue_id=sh.venue_id and sh.show_id=? and s.seat_id not in (select seat_id from booked_seats where show_id=?)"
            params = (show_id,show_id)
            cursor.execute(query,params)
            results=cursor.fetchall()
            if results:
                all_seats=[Seat(*result) for result in results]
                app_logger.info(f"Found {len(all_seats)} seats")
                return all_seats
            else:
                app_logger.info(f"{show_id} has no seats")
                return []
        except sqlite3.Error as error:
            app_logger.error(f"Failed: {error}")
            raise

    def get_booked_seats_by_show_id(self,show_id):
        try:
            cursor = self.conn.cursor()
            query="select seat_id from booked_seats where show_id=?"
            params = (show_id,)
            cursor.execute(query,params)
            results=cursor.fetchall()
            if results:
                all_seats=[result[0] for result in results]
                app_logger.info(f"Found {len(all_seats)} booked seats")
                return all_seats
            else:
                app_logger.info(f"{show_id} has no booked seats")
                return []
        except sqlite3.Error as error:
            app_logger.error(f"Failed: {error}")
            raise

    def set_show_price(self, show_id, category, price):
        try:
            cursor = self.conn.cursor()
            query = "insert into show_pricing(show_id, category, price) values(?, ?, ?) on conflict(show_id, category) do update set price = excluded.price"
            params = (show_id, category, price)
            cursor.execute(query, params)
            app_logger.info(f"Inserted {show_id} show_pricing")
        except sqlite3.Error as error:
            app_logger.error(f"Failed: {error}")
            raise

    def get_seat_categories_for_show(self, show_id):
        try:
            cursor = self.conn.cursor()
            query = "select distinct s.category from seats s ,shows sh where s.venue_id = sh.venue_id and sh.show_id = ?"
            params = (show_id,)
            cursor.execute(query, params)
            results = cursor.fetchall()
            return [result[0] for result in results]
        except sqlite3.Error as error:
            app_logger.error(f"Failed to get seat categories: {error}")
            raise

    def get_shows_by_user_id(self, user_id):
        try:
            cursor = self.conn.cursor()
            query = "select s.show_id,s.movie_event_id,s.venue_id,s.start_time,s.end_time from shows s,movie_events me where s.movie_event_id = me.movie_event_id and me.user_id = ?"
            params = (user_id,)
            cursor.execute(query, params)
            results = cursor.fetchall()
            if results:
                return [Show(*result) for result in results]
            return []
        except sqlite3.Error as error:
            app_logger.error(f"Failed to get user's shows: {error}")
            raise