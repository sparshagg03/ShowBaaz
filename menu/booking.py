from exceptions.exceptions import ValidationError
from services.MovieEvent import MovieEventService
from services.Venue import VenueService
from services.Show import ShowService
from services.Booking import BookingService
from utils.help_time_format import format_time
movie_event_service = MovieEventService()
venue_service = VenueService()
show_service = ShowService()
booking_service = BookingService()

class BookMenu:
    @staticmethod
    def select_venue(movie_event_id):
        venues = venue_service.get_venues_for_movie_event(movie_event_id)
        if not venues:
            print("No venues available.")
            return None
        for venue in venues:
            print(
                f"{venue.venue_id}. "
                f"{venue.venue_name} - "
                f"{venue.venue_address}"
            )
        while True:
            try:
                venue_choice = int(input("Enter Venue: "))
                if venue_choice < 1 or venue_choice > len(venues):
                    raise ValidationError(f"Venue selection must be between 1 and {len(venues)}")
                else:
                    break
            except ValidationError as e:
                print(e)
                continue
            except ValueError as e:
                print("Choice must be an integer")
                continue
        return venues[venue_choice-1]

    @staticmethod
    def select_show(movie_event_id,venue_id):
        shows = show_service.get_shows_by_event_id_and_venue_id(movie_event_id,venue_id)
        if not shows:
            print("No shows available.")
            return None
        for i,show in enumerate(shows):
            print(
                f"{i+1}. "
                f"{format_time(show.start_time)} - {format_time(show.end_time)}"
            )
        while True:
            try:
                show_choice=int(input("Enter Show: "))
                if show_choice<1 or show_choice>len(shows):
                    raise ValidationError(f"Show selection must be between 1 and {len(shows)}")
                else:
                    break
            except ValidationError as e:
                print(e)
                continue
            except ValueError as e:
                print("Choice must be an integer")
                continue
        return shows[show_choice-1]

    def select_seats(self,show_id):
        available_seats = booking_service.show_seat_map(show_id)
        if not available_seats:
            print("No seats are available for this show.")
            return None
        for seat in available_seats:
            print(
                f"{seat.seat_name} "
                f"({seat.category})"
            )
        print("1. Select seats manually")
        print("2. Show suggested")
        while True:
            try:
                seat_choice=input("Enter choice: ")
                if seat_choice=="1":
                    seat_ids=self.select_seats_manually(available_seats)
                    break
                elif seat_choice == "2":
                    seat_ids = self.suggest_seats(show_id)
                    break
                else:
                    print("Invalid choice.")
            except ValueError as e:
                print(e)
                continue
        return seat_ids

    @staticmethod
    def suggest_seats(show_id):
        while True:
            try:
                num_of_seats=int(input("Enter number of seats: "))
                if num_of_seats < 1:
                    raise ValidationError(f"Number of seats must be at least 1")
                seat_ids=booking_service.suggest_seats(show_id, num_of_seats)
                suggested_seats=booking_service.show_seat_map(show_id)
                print("Suggested seats:")
                for seat in suggested_seats:
                    if seat.seat_id in seat_ids:
                        print(f"{seat.seat_name}",end=" ")
                break
            except ValidationError as e:
                print(e)
                continue
        return seat_ids

    @staticmethod
    def select_seats_manually(available_seats):
        available_seat_map = {seat.seat_name: seat for seat in available_seats}
        while True:
            try:
                selected_numbers = input("Enter seat numbers separated by spaces: ").split()
                if not selected_numbers:
                    raise ValidationError("At least one seat must be selected.")
                if len(selected_numbers) != len(set(selected_numbers)):
                    raise ValidationError("Duplicate seats cannot be selected.")
                seat_ids = []
                for seat_number in selected_numbers:
                    if seat_number not in available_seat_map:
                        raise ValidationError(f"Seat {seat_number} is not available.")
                    seat_ids.append(available_seat_map[seat_number].seat_id)
                return seat_ids
            except ValidationError as error:
                print(error)

    def book_tickets(self,user):
        movie_events = movie_event_service.get_available_movie_events()
        if not movie_events:
            print("No movies/events are currently available.")
            return None
        for i,event in enumerate(movie_events):
            print(f"{i+1} {event.title} ({event.event_type})")

        while True:
            try:
                movie_choice=int(input("Enter Movie/Event selection: "))
                if movie_choice<1 or movie_choice>len(movie_events):
                    raise ValidationError(f"Movie/Event selection must be between 1 and {len(movie_events)}")
                else:
                    break
            except ValidationError as e:
                print(e)
                continue
            except ValueError as e:
                print("Choice must be an integer")
                continue
        selected_movie_event=movie_events[movie_choice-1]
        selected_venue=self.select_venue(selected_movie_event.movie_event_id)
        if selected_venue is None:
            return None
        selected_show=self.select_show(selected_movie_event.movie_event_id,selected_venue.venue_id)
        if selected_show is None:
            return None
        selected_seat_ids=self.select_seats(selected_show.show_id)
        if selected_seat_ids is None:
            return None
        try:
            booking=booking_service.create_booking(user.user_id, selected_show.show_id, selected_seat_ids)
            print("\nBooking Successful.")
        except ValidationError as e:
            print(e)

    @staticmethod
    def show_bookings_user_id(user_id):
        bookings=booking_service.get_user_bookings(user_id)
        if not bookings:
            print("No bookings are available for this user.")
            return None
        else:
            for index, user_booking in enumerate(bookings, start=1):
                print(
                    f"{index}. "
                    f"Booking ID: {user_booking.booking_id} | "
                    f"Show ID: {user_booking.show_id} | "
                    f"Status: {user_booking.status} | "
                    f"Amount: ${user_booking.total_amount}"
                )
            return bookings

    def get_user_booking_status(self,user_id):
        bookings=self.show_bookings_user_id(user_id)
        if not bookings:
            return None
        while True:
            try:
                user_choice=int(input("Enter booking number to view status: "))
                if user_choice<1 or user_choice>len(bookings):
                    raise ValidationError(f"Selection must be between 1 and {len(bookings)}")
                selected_booking = bookings[user_choice - 1]
                status = booking_service.get_booking_status(selected_booking.booking_id)
                print(
                    f"Booking {selected_booking.booking_id} "
                    f"status: {status}"
                )
                break
            except ValidationError as error:
                print(error)
                continue
            except ValueError:
                print("Choice must be an integer.")
                continue

    def cancel_booking(self,user):
        bookings = self.show_bookings_user_id(user.user_id)
        if not bookings:
            return
        while True:
            try:
                user_booking_choice = int(input("Enter booking number to cancel: "))
                if user_booking_choice < 1 or user_booking_choice > len(bookings):
                    raise ValidationError(f"Selection must be between 1 and {len(bookings)}")
                selected_booking = bookings[user_booking_choice - 1]
                if selected_booking.status == "CANCELLED":
                    print("This booking is already cancelled.")
                    return
                booking_service.cancel_booking(selected_booking.booking_id)
                print("Booking cancelled successfully.")
                return
            except ValidationError as error:
                print(error)
            except ValueError:
                print("Choice must be an integer.")