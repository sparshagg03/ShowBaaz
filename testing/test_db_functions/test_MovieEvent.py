import sqlite3
from unittest import TestCase
from unittest.mock import patch,Mock
from db_functions.MovieEvent import MovieEventDB
from models.movieevent import MovieEvent

class TestMovieEventDB(TestCase):
    def setUp(self):
        self.mock_con=Mock()
        self.mock_curs=Mock()

    @patch('db_functions.MovieEvent.app_logger')
    @patch('db_functions.MovieEvent.DatabaseConnection')
    def test_add_movie_event_query(self,db_mocked,logger_mocked):
        db_mocked.return_value.get_connection.return_value=self.mock_con
        self.mock_con.cursor.return_value=self.mock_curs
        self.mock_curs.lastrowid=1

        mov_db=MovieEventDB()
        mov_eve=MovieEvent(None,1,"ABC","MOV")

        result=mov_db.add_movie_event(mov_eve)
        self.mock_curs.execute.assert_called_once_with("insert into movie_events(user_id,title,event_type) values (?,?,?)",(mov_eve.user_id,mov_eve.title,mov_eve.event_type))
        self.mock_con.commit.assert_called_once()
        self.assertEqual(result,1)
        logger_mocked.debug.assert_called_once()

    @patch('db_functions.MovieEvent.app_logger')
    @patch('db_functions.MovieEvent.DatabaseConnection')
    def test_add_movie_event_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        mov_db = MovieEventDB()
        mov_eve = MovieEvent(None, 1, "ABC", "MOV")

        self.mock_curs.execute.side_effect=sqlite3.Error("Database Error")
        with self.assertRaises(sqlite3.Error):
            mov_db.add_movie_event(mov_eve)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.MovieEvent.app_logger')
    @patch('db_functions.MovieEvent.DatabaseConnection')
    def test_get_available_movie_events_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        self.mock_curs.fetchall.side_effect=[[(1,1,"ABC","MOV")],[]]

        mov_db = MovieEventDB()
        result = mov_db.get_available_movie_events()[0]
        result1=mov_db.get_available_movie_events()

        self.assertEqual(result.movie_event_id, 1)
        self.assertEqual(result.user_id, 1)
        self.assertEqual(result.title, "ABC")
        self.assertEqual(result.event_type, "MOV")
        self.assertEqual(result1, [])
        logger_mocked.info.assert_called_once()
        logger_mocked.warning.assert_called_once()

    @patch('db_functions.MovieEvent.app_logger')
    @patch('db_functions.MovieEvent.DatabaseConnection')
    def test_get_available_movie_events_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        self.mock_curs.execute.side_effect = sqlite3.Error("Database Error")

        mov_db = MovieEventDB()
        with self.assertRaises(sqlite3.Error):
            mov_db.get_available_movie_events()
        logger_mocked.error.assert_called_once()

    @patch('db_functions.MovieEvent.app_logger')
    @patch('db_functions.MovieEvent.DatabaseConnection')
    def test_get_movie_event_by_id_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        self.mock_curs.fetchall.side_effect = [[(1, 1, "ABC", "MOV")], []]

        mov_db = MovieEventDB()
        result = mov_db.get_movie_event_by_id(1)[0]
        result1 = mov_db.get_movie_event_by_id(1)

        self.assertEqual(result.movie_event_id, 1)
        self.assertEqual(result.user_id, 1)
        self.assertEqual(result.title, "ABC")
        self.assertEqual(result.event_type, "MOV")
        self.assertEqual(result1, [])
        self.assertEqual(logger_mocked.info.call_count,2)

    @patch('db_functions.MovieEvent.app_logger')
    @patch('db_functions.MovieEvent.DatabaseConnection')
    def test_get_movie_events_by_id_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        self.mock_curs.execute.side_effect = sqlite3.Error("Database Error")

        mov_db = MovieEventDB()
        with self.assertRaises(sqlite3.Error):
            mov_db.get_movie_event_by_id(1)
        logger_mocked.error.assert_called_once()