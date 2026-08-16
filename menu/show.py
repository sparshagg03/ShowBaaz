from exceptions.exceptions import ValidationError,InvalidShowTimeError
from services.MovieEvent import MovieEventService
from services.Venue import VenueService
from services.Show import ShowService
from models.show import Show
from utils.help_time_format import format_time

movie_event_service = MovieEventService()
venue_service = VenueService()
show_service = ShowService()

class ShowMenu:
    @staticmethod
    def add_show(user):
        movie_events = (movie_event_service.get_movie_event_by_id(user.user_id))
        if not movie_events:
            print("No movies/events available.")
            return
        for i,event in enumerate(movie_events):
            print(
                f"{i+1}. "
                f"{event.title} ({event.event_type})"
            )
        while True:
            try:
                movie_choice = int(input("Enter movie/event number: "))
                if movie_choice < 1 or movie_choice > len(movie_events):
                    raise ValidationError(f"Selection must be between 1 and {len(movie_events)}")
                break
            except ValidationError as error:
                print(error)
            except ValueError:
                print("Choice must be an integer.")
        selected_event = movie_events[movie_choice - 1]
        venues = venue_service.get_venues_by_user_id(user.user_id)
        if not venues:
            print("No venues available.")
            return
        for venue in venues:
            print(
                f"{venue.venue_id}. "
                f"{venue.venue_name} - "
                f"{venue.venue_address}"
            )
        while True:
            try:
                venue_choice = int(input("Enter venue number: "))
                if venue_choice < 1 or venue_choice > len(venues):
                    raise ValidationError(f"Selection must be between 1 and {len(venues)}")
                break
            except ValidationError as error:
                print(error)
            except ValueError:
                print("Choice must be an integer.")
        selected_venue = venues[venue_choice - 1]
        start_time = input("Enter start time(HH:MM): ")
        end_time = input("Enter end time(HH:MM): ")
        try:
            show = Show(None,selected_event.movie_event_id,selected_venue.venue_id,start_time,end_time)
            added_show=show_service.add_show(show)
            print("Show added successfully.")
            while True:
                category = input("Enter seat category (or 'done' to finish): ").upper()
                if category == "DONE":
                    break
                try:
                    price = int(input(f"Enter price for {category}: "))
                    show_service.set_show_price(added_show.show_id,category,price)
                except ValueError:
                    print("Price must be an integer.")
                except ValidationError as error:
                    print(error)
        except ValidationError as error:
            print(f"Failed to add show: {error}")
            return
        except InvalidShowTimeError as error:
            print(f"Failed to add show: {error}")
            return

    @staticmethod
    def set_show_prices(user):
        shows = show_service.get_shows_by_user_id(user.user_id)
        if not shows:
            print("You have no shows available.")
            return
        for i, show in enumerate(shows):
            print(
                f"{i+1}. "
                f"Show ID: {show.show_id} | "
                f"{format_time(show.start_time)} - "
                f"{format_time(show.end_time)}"
            )
        while True:
            try:
                show_choice = int(input("Enter show number: "))
                if show_choice < 1 or show_choice > len(shows):
                    raise ValidationError(f"Selection must be between 1 and {len(shows)}")
                selected_show = shows[show_choice - 1]
                break
            except ValidationError as error:
                print(error)
            except ValueError:
                print("Choice must be an integer.")
        categories = show_service.get_seat_categories_for_show(selected_show.show_id)
        if not categories:
            print("No seat categories are available for this show.")
            return
        for category in categories:
            while True:
                try:
                    price = int(input(f"Enter price for {category}: "))
                    if price <= 0:
                        raise ValidationError("Price must be greater than zero")
                    show_service.set_show_price(selected_show.show_id,category,price)
                    break
                except ValidationError as error:
                    print(error)
                except ValueError:
                    print("Price must be an integer.")
        print("Show prices set successfully.")