import sqlite3
from db_functions.Venue import VenueDB
from models.venue import Venue
from exceptions.exceptions import ValidationError
from models.seat import Seat
from logger.logger import app_logger

class VenueService:
    def __init__(self):
        self.venue_db=VenueDB()

    def add_venue(self,venue_name,venue_address,user_id):
        try:
            if not venue_name or not venue_address or venue_name.isspace() or venue_address.isspace():
                raise ValidationError('Venue Name or Venue Address cannot be empty')
            venue=Venue(None,venue_name,venue_address,user_id)
            user_venues=self.venue_db.get_venues_by_user_id(user_id)
            for u_venue in user_venues:
                if u_venue.venue_name==venue_name and u_venue.venue_address==venue_address:
                    raise ValidationError('Venue Already Exists')
            venue.venue_id=self.venue_db.add_venue(venue,)
            app_logger.info(f"Venue {venue.venue_id} Added Successfully")
            return venue
        except ValidationError as e:
            app_logger.error(str(e))
            raise

    def get_venues_for_movie_event(self, movie_event_id):
        return self.venue_db.get_venues_for_movie_events(movie_event_id)

    def add_seat(self, venue_id, seat_number, category):
        try:
            if not seat_number or seat_number.isspace() or not category or category.isspace():
                raise ValidationError("Seat number or Category cannot be empty")
            seat_to_add = Seat(None,seat_number,venue_id,category)
            #print("DEBUG venue_id:", seat.venue_id)
            seats=self.venue_db.get_seats_for_venue(venue_id)
            for seat in seats:
                if seat.seat_name == seat_to_add.seat_name:
                    raise ValidationError("Seat number already exists")
            seat_to_add.seat_id = self.venue_db.add_seat(seat_to_add)
            app_logger.info(f"Seat {seat_to_add.seat_id} Added Successfully")
            return seat_to_add
        except ValidationError as e:
            app_logger.error(str(e))
            raise

    def get_venues_by_user_id(self, user_id):
        return self.venue_db.get_venues_by_user_id(user_id)
