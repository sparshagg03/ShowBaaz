from exceptions.exceptions import ValidationError
from services.MovieEvent import MovieEventService

movie_event_service = MovieEventService()
class MovieEventMenu:
    @staticmethod
    def add_movie_event(user):
        title = input("Enter movie/event title: ")
        event_type = input("Enter event type: ")
        try:
            movie_event = movie_event_service.add_movie_event(user.user_id,title,event_type)
            print("Movie/Event added successfully.")
            print(f"Movie/Event ID: {movie_event.movie_event_id}")
            print(f"Title: {movie_event.title}")
            print(f"Event Type: {movie_event.event_type}")
        except ValidationError as error:
            print(f"Failed to add Movie/Event: {error}")