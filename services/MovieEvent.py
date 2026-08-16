from db_functions.MovieEvent import MovieEventDB
from models.movieevent import MovieEvent
from exceptions.exceptions import ValidationError
from logger.logger import app_logger

class MovieEventService:
    def __init__(self):
        self.MovieEvent_db=MovieEventDB()

    def add_movie_event(self,user_id,title,event_type):
        try:
            if not title or title.isspace():
                raise ValidationError('Title is required')
            if not event_type or event_type.isspace():
                raise ValidationError('Event type is required')
            movie_event=MovieEvent(None,user_id,title,event_type)
            movie_event.movie_event_id=self.MovieEvent_db.add_movie_event(movie_event)
            app_logger.info(f"Movie Event {movie_event.movie_event_id} added")
            return movie_event
        except ValidationError as e:
            app_logger.error(str(e))
            raise

    def get_available_movie_events(self):
        all_movie_events=self.MovieEvent_db.get_available_movie_events()
        if all_movie_events:
            app_logger.info(f"Found {len(all_movie_events)} Movie Events")
            return all_movie_events
        else:
            app_logger.info(f"No Movie Events found")
            return []

    def get_movie_event_by_id(self,user_id):
        return self.MovieEvent_db.get_movie_event_by_id(user_id)
