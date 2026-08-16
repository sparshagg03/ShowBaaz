import sqlite3
from unittest import TestCase
from unittest.mock import patch,Mock
from db_functions.Venue import VenueDB
from models.venue import Venue
from models.seat import Seat

class TestVenueDB(TestCase):
    def setUp(self):
        self.mock_con=Mock()
        self.mock_curs=Mock()

    @patch('db_functions.Venue.DatabaseConnection')
    def test_add_venue_query(self,db_mocked):
        db_mocked.return_value.get_connection.return_value=self.mock_con
        self.mock_con.cursor.return_value=self.mock_curs
        self.mock_curs.lastrowid=1

        v_db=VenueDB()
        venue=Venue(1,"VenueName","VenueAddress",2)
        result=v_db.add_venue(venue)

        self.mock_curs.execute.assert_called_once()
        self.mock_con.commit.assert_called_once()
        self.assertEqual(result,1)

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_add_venue_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        v_db = VenueDB()
        venue = Venue(1, "VenueName", "VenueAddress", 2)

        with self.assertRaises(sqlite3.Error):
            v_db.add_venue(venue)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_get_venues_for_movie_events_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.side_effect = [[(1, "VenueName", "VenueAddress", 2)],[]]

        v_db = VenueDB()
        result = v_db.get_venues_for_movie_events(1)[0]
        result1=v_db.get_venues_for_movie_events(1)

        self.assertEqual(result.venue_id, 1)
        self.assertEqual(result.venue_name, "VenueName")
        self.assertEqual(result.venue_address, "VenueAddress")
        self.assertEqual(result.user_id, 2)
        self.assertEqual(result1, [])
        self.assertEqual(logger_mocked.info.call_count, 2)

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_get_venues_for_movie_events_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        v_db = VenueDB()
        with self.assertRaises(sqlite3.Error):
            v_db.get_venues_for_movie_events(1)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Venue.DatabaseConnection')
    def test_add_seat_query(self, db_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.lastrowid=1

        v_db = VenueDB()
        seat = Seat(1, "SeatName", 2, "CATEGORY")
        result = v_db.add_seat(seat)

        self.mock_curs.execute.assert_called_once()
        self.mock_con.commit.assert_called_once()
        self.assertEqual(result, 1)

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_add_seat_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        v_db = VenueDB()
        seat = Seat(1, "SeatName", 2, "CATEGORY")
        with self.assertRaises(sqlite3.Error):
            v_db.add_seat(seat)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_get_venues_by_user_id_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.return_value = [(1, "VenueName", "VenueAddress", 2)]

        v_db = VenueDB()
        result = v_db.get_venues_by_user_id(1)[0]

        self.mock_curs.execute.assert_called_once()
        self.assertEqual(result.venue_id, 1)
        self.assertEqual(result.venue_name, "VenueName")
        self.assertEqual(result.venue_address, "VenueAddress")
        self.assertEqual(result.user_id, 2)
        logger_mocked.info.assert_called_once()

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_get_venues_by_user_id_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        v_db = VenueDB()
        with self.assertRaises(sqlite3.Error):
            v_db.get_venues_by_user_id(1)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_get_seats_for_venue_success(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        self.mock_curs.fetchall.return_value = [(1, "A1", 10, "Gold")]

        venue_db = VenueDB()
        result = venue_db.get_seats_for_venue(10)[0]

        self.assertEqual(result.seat_id, 1)
        self.assertEqual(result.seat_name, "A1")
        self.assertEqual(result.venue_id, 10)
        self.assertEqual(result.category, "Gold")
        self.mock_curs.execute.assert_called_once()
        logger_mocked.debug.assert_called_once()

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_get_seats_for_venue_no_seats(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.return_value = []

        venue_db = VenueDB()
        result = venue_db.get_seats_for_venue(10)

        self.assertEqual(result, [])
        self.mock_curs.execute.assert_called_once()
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Venue.app_logger')
    @patch('db_functions.Venue.DatabaseConnection')
    def test_get_seats_for_venue_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error("Database error")

        venue_db = VenueDB()

        with self.assertRaises(sqlite3.Error):
            venue_db.get_seats_for_venue(10)
        logger_mocked.error.assert_called_once()


