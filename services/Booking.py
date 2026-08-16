import sqlite3
from db_functions.Booking import BookingDB
from models.booking import Booking
from exceptions.exceptions import ValidationError
from db_functions.show import ShowDB
from logger.logger import app_logger

class BookingService:
    def __init__(self):
        self.bookings_db=BookingDB()
        self.show_db=ShowDB()

    def create_booking(self,user_id,show_id,seat_ids):
        try:
            if not seat_ids:
                raise ValidationError("At least one seat is required")
            if len(seat_ids) != len(set(seat_ids)):
                raise ValidationError("Duplicate seats selected")
            available_seats=self.show_db.get_available_seats_by_show_id(show_id)
            seat_map={seat.seat_id:seat for seat in available_seats}
            total_amt=0
            for seat_id in seat_ids:
                if seat_map.get(seat_id) is None:
                    raise ValidationError("Invalid seat_id")
                price=self.bookings_db.get_price_by_seat_category(show_id,seat_map[seat_id].category)
                if price is None:
                    raise ValidationError("Price not available")
                total_amt+=price
            booking=Booking(None,user_id,show_id,"CONFIRMED",total_amt)
            booking.booking_id=self.bookings_db.create_booking(booking)
            for seat_id in seat_ids:
                self.bookings_db.add_booking_seat(booking.booking_id,show_id,seat_id)
            self.bookings_db.conn.commit()
            app_logger.info(f"Booking {booking.booking_id} created successfully")
            return booking
        except ValidationError as error:
            app_logger.error(str(error))
            raise error
        except sqlite3.Error as error:
            app_logger.error(f"Rolled Back: {error}")
            self.bookings_db.conn.rollback()
            raise error

    def suggest_seats(self,show_id,number_of_seats):
        if number_of_seats <= 0:
            raise ValidationError("Number of seats must be positive")
        available_seats=self.show_db.get_available_seats_by_show_id(show_id)
        if len(available_seats) < number_of_seats:
            raise ValidationError("Not enough available seats")
        groups={}
        for seat in available_seats:
            row = seat.seat_name[0]
            number = int(seat.seat_name[1:])
            key=(row,seat.category)
            if groups.get(key) is not None:
                groups[key].append((number,seat))
            else:
                groups[key] = [(number,seat)]
        for seats in groups.values():
            seats.sort(key=lambda x: x[0])
            for i in range(len(seats) - number_of_seats + 1):
                group = seats[i:i + number_of_seats]
                numbers = [number for number, seat in group]
                if all(numbers[j] == numbers[j - 1] + 1 for j in range(1, len(numbers))):
                    app_logger.info(f"Suggested {number_of_seats} seats for Show:{show_id}")
                    return [seat.seat_id for number, seat in group]
        app_logger.info(f"Couldn't provide {number_of_seats} together")
        return [seat.seat_id for seat in available_seats[:number_of_seats]]

    def show_seat_map(self,show_id):
        return self.show_db.get_available_seats_by_show_id(show_id)

    def get_user_bookings(self,user_id):
        try:
            user_bookings=self.bookings_db.get_bookings_by_user_id(user_id)
            if user_bookings is None:
                raise ValidationError("No bookings available")
            app_logger.info(f"Found {len(user_bookings)} bookings for User {user_id}")
            return user_bookings
        except ValidationError as error:
            app_logger.error(str(error))
            raise

    def get_booking_status(self, booking_id):
        try:
            booking=self.bookings_db.get_booking_by_booking_id(booking_id)
            if booking is None:
                raise ValidationError("No booking available")
            app_logger.info(f"Status of Booking {booking_id} : {booking.status}")
            return booking.status
        except ValidationError as error:
            app_logger.error(str(error))
            raise

    def cancel_booking(self,booking_id):
        try:
            booking=self.bookings_db.get_booking_by_booking_id(booking_id)
            if booking.status=="CANCELLED":
                raise ValidationError("Booking already cancelled")
            self.bookings_db.update_booking_status(booking.booking_id,"CANCELLED")
            self.bookings_db.delete_booked_seats(booking.booking_id)
            self.bookings_db.conn.commit()
            app_logger.info(f"Booking {booking_id} cancelled successfully")
        except ValidationError as error:
            app_logger.error(str(error))
            raise