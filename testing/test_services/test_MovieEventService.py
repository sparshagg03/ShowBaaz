from unittest.mock import patch
from unittest import TestCase
from exceptions.exceptions import ValidationError
from models.movieevent import MovieEvent
from services.MovieEvent import MovieEventService


class TestMovieEventService(TestCase):

    @patch('services.MovieEvent.app_logger')
    @patch('services.MovieEvent.MovieEventDB')
    def test_add_movie_event_invalid(self, mocked_get, logger_mocked):
        movie_event_service = MovieEventService()
        invalid = [("", "CONCERT"),("Movie Title", ""),(" ", "CONCERT"),("Movie Title", " "),("", ""),(" ", " "),]

        for title, event_type in invalid:
            with self.assertRaises(ValidationError):
                movie_event_service.add_movie_event(1, title, event_type)
        self.assertEqual(logger_mocked.error.call_count, 6)

    @patch('services.MovieEvent.app_logger')
    @patch('services.MovieEvent.MovieEventDB')
    def test_add_movie_event_success(self, mocked_get, logger_mocked):
        mocked_get.return_value.add_movie_event.return_value = 1

        movie_event_service = MovieEventService()
        result = movie_event_service.add_movie_event(2,"Avengers","MOVIE")

        self.assertEqual(result.movie_event_id, 1)
        self.assertEqual(result.user_id, 2)
        self.assertEqual(result.title, "Avengers")
        self.assertEqual(result.event_type, "MOVIE")
        mocked_get.return_value.add_movie_event.assert_called_once()
        logger_mocked.info.assert_called_once()

    @patch('services.MovieEvent.app_logger')
    @patch('services.MovieEvent.MovieEventDB')
    def test_get_available_movie_events(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_available_movie_events.return_value = [MovieEvent(1, 2, "Avengers", "MOVIE")]

        movie_event_service = MovieEventService()
        result = movie_event_service.get_available_movie_events()[0]

        self.assertEqual(result.movie_event_id, 1)
        self.assertEqual(result.user_id, 2)
        self.assertEqual(result.title, "Avengers")
        self.assertEqual(result.event_type, "MOVIE")

    @patch('services.MovieEvent.app_logger')
    @patch('services.MovieEvent.MovieEventDB')
    def test_get_available_movie_events_empty(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_available_movie_events.return_value = []

        movie_event_service = MovieEventService()
        result = movie_event_service.get_available_movie_events()

        self.assertEqual(result, [])
        logger_mocked.info.assert_called_once_with("No Movie Events found")

    @patch('services.MovieEvent.app_logger')
    @patch('services.MovieEvent.MovieEventDB')
    def test_get_available_movie_events_found(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_available_movie_events.return_value = [MovieEvent(1, 2, "Avengers", "MOVIE"),MovieEvent(2, 3, "Batman", "MOVIE")]

        movie_event_service = MovieEventService()
        result = movie_event_service.get_available_movie_events()

        self.assertEqual(len(result), 2)
        logger_mocked.info.assert_called_once()

    @patch('services.MovieEvent.MovieEventDB')
    def test_get_movie_event_by_id(self, mocked_get):
        mocked_get.return_value.get_movie_event_by_id.return_value = \
            MovieEvent(1, 2, "Avengers", "MOVIE")

        movie_event_service = MovieEventService()
        result = movie_event_service.get_movie_event_by_id(1)

        self.assertEqual(result.movie_event_id, 1)
        self.assertEqual(result.user_id, 2)
        self.assertEqual(result.title, "Avengers")
        self.assertEqual(result.event_type, "MOVIE")
        mocked_get.return_value.get_movie_event_by_id.assert_called_once()