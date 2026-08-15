import sqlite3
from db.connection import DatabaseConnection
from models.venue import Venue
from exceptions.exceptions import ValidationError
from models.seat import Seat
from logger.logger import app_logger


class VenueDB:
    def __init__(self):
        self.db=DatabaseConnection()
        self.conn=self.db.get_connection()

    def add_venue(self,venue):
        try:
            cursor=self.conn.cursor()
            params=(venue.venue_name,venue.venue_address,venue.user_id)
            query="insert into venue(venue_name,venue_address,user_id) values (?,?,?)"
            cursor.execute(query,params)
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            app_logger.error(str(e))
            raise

    def get_venues_for_movie_events(self,movie_event_id):
        try:
            cursor=self.conn.cursor()
            query="select v.venue_id,v.venue_name,v.venue_address,v.user_id from venue v,shows s where v.venue_id=s.venue_id and s.movie_event_id=?"
            params=(movie_event_id,)
            cursor.execute(query,params)
            results=cursor.fetchall()
            if results:
                all_venues=[Venue(*result) for result in results]
                app_logger.info(f"Found {len(all_venues)} venues for movie event {movie_event_id}")
                return all_venues
            else:
                app_logger.info(f"No venues for movie event {movie_event_id}")
                return []
        except sqlite3.Error as e:
            app_logger.error(str(e))
            raise

    def add_seat(self,seat):
        try:
            cursor=self.conn.cursor()
            params=(seat.venue_id,seat.seat_name,seat.category)
            query="insert into seats(venue_id,seat_number,category) values (?,?,?)"
            cursor.execute(query,params)
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            app_logger.error(str(e))
            raise

    def get_seats_for_venue(self,venue_id):
        try:
            cursor=self.conn.cursor()
            query="select seat_id,seat_number,venue_id,category from seats where venue_id=?"
            params=(venue_id,)
            cursor.execute(query,params)
            results=cursor.fetchall()
            if results:
                all_seats=[Seat(*result) for result in results]
                app_logger.debug(f"Found {len(all_seats)} seats for venue {venue_id}")
                return all_seats
            else:
                app_logger.error(f"No seats for venue {venue_id}")
                return []
        except sqlite3.Error as e:
            app_logger.error(str(e))
            raise

    def get_venues_by_user_id(self,user_id):
        try:
            cursor = self.conn.cursor()
            query = "select venue_id, venue_name, venue_address,user_id from venue where user_id=?"
            params=(user_id,)
            cursor.execute(query,params)
            results = cursor.fetchall()
            app_logger.info(f"Found {len(results)} venues")
            return [Venue(*result) for result in results]
        except sqlite3.Error as e:
            app_logger.error(str(e))
            raise

