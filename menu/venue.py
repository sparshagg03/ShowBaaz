from exceptions.exceptions import ValidationError
from services.Venue import VenueService

venue_service = VenueService()
class VenueMenu:
    @staticmethod
    def add_venue(user):
        venue_name = input("Enter venue name: ")
        venue_address = input("Enter venue address: ")
        try:
            venue = venue_service.add_venue(venue_name,venue_address,user.user_id)
            print("Venue added successfully.")
            print(f"Venue ID: {venue.venue_id}")
            print(f"Name: {venue.venue_name}")
            print(f"Address: {venue.venue_address}")
        except ValidationError as error:
            print(f"Failed to add venue: {error}")
    @staticmethod
    def add_seat(user):
        venues = venue_service.get_venues_by_user_id(user.user_id)
        if not venues:
            print("No venues available.")
            return
        for i,venue in enumerate(venues):
            print(
                f"{i+1}. "
                f"{venue.venue_name} - "
                f"{venue.venue_address}"
            )
        while True:
            try:
                choice=int(input("Enter venue number: "))
                if choice < 1 or choice > len(venues):
                    raise ValidationError(f"Selection must be between 1 and {len(venues)}")
                break
            except ValidationError as error:
                print(error)
            except ValueError:
                print("Choice must be an integer.")
        selected_venue = venues[choice - 1]
        seat_number = input("Enter seat number (e.g. A1): ")
        category = input("Enter seat category: ")
        try:
            seat = venue_service.add_seat(selected_venue.venue_id,seat_number,category)
            print("Seat added successfully.")
            print(f"Seat ID: {seat.seat_id}")
            print(f"Seat Number: {seat.seat_name}")
            print(f"Category: {seat.category}")
        except ValidationError as error:
            print(f"Failed to add seat: {error}")