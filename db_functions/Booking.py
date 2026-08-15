import sqlite3
from models.booking import Booking
from db.connection import DatabaseConnection
from logger.logger import app_logger

class BookingDB:
    def __init__(self):
        self.db=DatabaseConnection()
        self.conn=self.db.get_connection()

    def create_booking(self,booking):
        try:
            cursor=self.conn.cursor()
            query="insert into bookings(show_id,user_id,status,total_amount) values(?,?,?,?)"
            params=(booking.show_id,booking.user_id,booking.status,booking.total_amount)
            cursor.execute(query,params)
            app_logger.debug(f"Booking {booking.show_id} created")
            return cursor.lastrowid
        except sqlite3.Error as error:
            app_logger.error(f"Failed to create booking: {error}")
            raise

    def get_bookings_by_user_id(self,user_id):
        try:
            cursor=self.conn.cursor()
            query="select booking_id,show_id,user_id,status,total_amount from bookings where user_id=?"
            params=(user_id,)
            cursor.execute(query,params)
            results=cursor.fetchall()
            if results:
                all_bookings=[Booking(*result) for result in results]
                app_logger.debug(f"{len(all_bookings)} bookings found for User:{user_id}")
                return all_bookings
            else:
                app_logger.debug(f"No bookings found for User:{user_id}")
                return []
        except sqlite3.Error as error:
            app_logger.error(f"Failed to get bookings: {error}")
            raise

    def get_booking_by_booking_id(self,booking_id):
        try:
            cursor=self.conn.cursor()
            query="select booking_id,user_id,show_id,status,total_amount from bookings where booking_id=?"
            params=(booking_id,)
            cursor.execute(query,params)
            result=cursor.fetchone()
            if result:
                app_logger.debug(f"Booking {booking_id} found")
                return Booking(*result)
            else:
                app_logger.debug(f"Booking {booking_id} not found")
                return None
        except sqlite3.Error as error:
            app_logger.error(f"Failed to get booking: {error}")
            raise

    def add_booking_seat(self,booking_id,show_id,seat_id):
        try:
            cursor=self.conn.cursor()
            query="insert into booked_seats(booking_id,show_id,seat_id) values(?,?,?)"
            params=(booking_id,show_id,seat_id)
            cursor.execute(query,params)
            app_logger.debug(f"Seat added: {seat_id} for Show:{show_id} for Booking:{booking_id}")
        except sqlite3.Error as error:
            app_logger.error(f"Failed to book seat: {error}")
            raise

    def get_price_by_seat_category(self,show_id,category):
        try:
            cursor=self.conn.cursor()
            query="select price from show_pricing where show_id=? and category=?"
            params=(show_id,category)
            cursor.execute(query,params)
            result=cursor.fetchone()
            if result:
                app_logger.debug(f"Show {show_id} seat price: {result[0]}")
                return result[0]
        except sqlite3.Error as error:
            app_logger.error(f"Failed to get price: {error}")
            raise

    def delete_booked_seats(self,booking_id):
        try:
            cursor=self.conn.cursor()
            query="delete from booked_seats where booking_id=?"
            params=(booking_id,)
            cursor.execute(query,params)
            app_logger.info(f"Deleted {cursor.rowcount} booked seats for Booking:{booking_id}")
        except sqlite3.Error as error:
            app_logger.error(f"Failed to delete booked seats: {error}")
            raise

    def update_booking_status(self, booking_id, status):
        try:
            cursor=self.conn.cursor()
            query="update bookings set status=? where booking_id=?"
            params=(status,booking_id)
            cursor.execute(query,params)
            app_logger.debug(f"Booking {booking_id} updated to {status}")
        except sqlite3.Error as error:
            app_logger.error(f"Failed to update booking status of Booking {booking_id}: {error}")
            raise