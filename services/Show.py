from db_functions.show import ShowDB
from models.show import Show
from exceptions.exceptions import ValidationError,InvalidShowTimeError
from logger.logger import app_logger
from datetime import datetime

class ShowService:
    def __init__(self):
        self.show_db=ShowDB()

    def add_show(self,show):
        try:
            if not show.start_time or not show.end_time or show.start_time.isspace() or show.end_time.isspace():
                raise InvalidShowTimeError("Invalid show time")
            start_time = parse_time(show.start_time)
            end_time = parse_time(show.end_time)
            if start_time >= end_time:
                raise InvalidShowTimeError("Show start time must be before end time.")
            show.start_time = start_time
            show.end_time = end_time
            overlapping_show=self.show_db.get_overlapping_show(show)
            if overlapping_show:
                raise InvalidShowTimeError("Overlapping show time already exists.")
            show.show_id=self.show_db.add_show(show)
            app_logger.info(f"Show {show.show_id} added successfully")
            return show
        except InvalidShowTimeError as error:
            app_logger.error(str(error))
            raise

    def get_shows_by_event_id_and_venue_id(self,movie_event_id,venue_id):
        return self.show_db.get_shows_by_event_id_and_venue_id(movie_event_id,venue_id)

    def get_seat_categories_for_show(self, show_id):
        return self.show_db.get_seat_categories_for_show(show_id)

    def set_show_price(self, show_id, category, price):
        try:
            if not category or category.isspace():
                raise ValidationError("Category cannot be empty")
            if price <= 0:
                raise ValidationError("Price must be greater than zero")
            self.show_db.set_show_price(show_id,category,price)
            self.show_db.conn.commit()
        except ValidationError as error:
            app_logger.error(str(error))
            raise

    def get_shows_by_user_id(self, user_id):
        return self.show_db.get_shows_by_user_id(user_id)

def parse_time(time):
    try:
        time_in_format = datetime.strptime(time, "%H:%M")
        return time_in_format.hour * 60 + time_in_format.minute
    except ValueError:
        raise InvalidShowTimeError("Time must be in HH:MM format.")