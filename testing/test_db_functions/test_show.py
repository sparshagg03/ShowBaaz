import sqlite3
from unittest import TestCase
from unittest.mock import patch,Mock
from db_functions.show import ShowDB
from models.show import Show
from models.seat import Seat

class TestShowDB(TestCase):
    def setUp(self):
        self.mock_con=Mock()
        self.mock_curs=Mock()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_add_show_query(self,db_mocked,logger_mocked):
        db_mocked.return_value.get_connection.return_value=self.mock_con
        self.mock_con.cursor.return_value=self.mock_curs
        self.mock_curs.lastrowid=1

        show_db=ShowDB()
        show=Show(None,1,1,"start_time","end_time")

        result=show_db.add_show(show)

        self.mock_curs.execute.assert_called_once()
        self.mock_con.commit.assert_called_once()
        self.assertEqual(result,1)
        logger_mocked.info.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_add_show_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect=sqlite3.Error("Database Error")

        show_db = ShowDB()
        show = Show(None, 1, 1, "start_time", "end_time")

        with self.assertRaises(sqlite3.Error):
            show_db.add_show(show)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_overlapping_show_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchone.side_effect=[(1,2,3,"start_time","end_time"),None]

        show_db = ShowDB()
        show = Show(None, 1, 1, "start_time", "end_time")

        result = show_db.get_overlapping_show(show)
        result1=show_db.get_overlapping_show(show)

        self.assertEqual(result.show_id, 1)
        self.assertEqual(result.movie_event_id, 2)
        self.assertEqual(result.venue_id, 3)
        self.assertEqual(result.start_time, "start_time")
        self.assertEqual(result.end_time, "end_time")
        self.assertEqual(result1, None)
        self.assertEqual(logger_mocked.info.call_count, 2)

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_overlapping_show_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error("Database Error")

        show_db = ShowDB()
        show = Show(None, 1, 1, "start_time", "end_time")

        with self.assertRaises(sqlite3.Error):
            show_db.get_overlapping_show(show)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_shows_by_event_id_and_venue_id_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.side_effect=[[(1,2,3,"start_time","end_time")],[]]

        show_db=ShowDB()
        result=show_db.get_shows_by_event_id_and_venue_id(1,2)[0]
        result1=show_db.get_shows_by_event_id_and_venue_id(1,2)

        self.assertEqual(result.show_id,1)
        self.assertEqual(result.movie_event_id,2)
        self.assertEqual(result.venue_id, 3)
        self.assertEqual(result.start_time, "start_time")
        self.assertEqual(result.end_time, "end_time")
        self.assertEqual(result1, [])
        self.assertEqual(logger_mocked.info.call_count, 2)

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_shows_by_event_id_and_venue_id_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        show_db = ShowDB()
        with self.assertRaises(sqlite3.Error):
            show_db.get_shows_by_event_id_and_venue_id(1, 2)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_available_seats_by_show_id_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.side_effect=[[(1,"ABC",2,"category")],[]]

        show_db = ShowDB()
        result=show_db.get_available_seats_by_show_id(1)[0]
        result1=show_db.get_available_seats_by_show_id(1)

        self.assertEqual(result.seat_id, 1)
        self.assertEqual(result.seat_name, "ABC")
        self.assertEqual(result.venue_id, 2)
        self.assertEqual(result.category, "category")
        self.assertEqual(result1,[])
        self.assertEqual(logger_mocked.info.call_count, 2)

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_available_seats_by_show_id_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.side_effect = sqlite3.Error("Database Error")

        show_db = ShowDB()

        with self.assertRaisesRegex(sqlite3.Error,"Database Error"):
            show_db.get_available_seats_by_show_id(1)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_booked_seats_by_show_id_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.side_effect = [[(1,)], []]

        show_db = ShowDB()
        result = show_db.get_booked_seats_by_show_id(1)[0]
        result1 = show_db.get_booked_seats_by_show_id(1)

        self.assertEqual(result, 1)
        self.assertEqual(result1, [])
        self.assertEqual(logger_mocked.info.call_count, 2)

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_booked_seats_by_show_id_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        show_db = ShowDB()
        with self.assertRaises(sqlite3.Error):
            show_db.get_booked_seats_by_show_id(1)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_set_show_price_success(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        show_db = ShowDB()
        show_db.set_show_price(1, "Gold", 500)

        self.mock_curs.execute.assert_called_once()
        logger_mocked.info.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_set_show_price_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error("Database error")

        show_db = ShowDB()

        with self.assertRaises(sqlite3.Error):
            show_db.set_show_price(1, "Gold", 500)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_seat_categories_for_show_success(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.return_value = [("Gold",),("Silver",),("Premium",)]

        show_db = ShowDB()
        result = show_db.get_seat_categories_for_show(1)

        self.assertEqual(result,["Gold", "Silver", "Premium"])
        self.mock_curs.execute.assert_called_once()

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_seat_categories_for_show_empty(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        self.mock_curs.fetchall.return_value = []

        show_db = ShowDB()
        result = show_db.get_seat_categories_for_show(1)

        self.assertEqual(result, [])

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_seat_categories_for_show_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error("Database error")

        show_db = ShowDB()

        with self.assertRaises(sqlite3.Error):
            show_db.get_seat_categories_for_show(1)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.show.DatabaseConnection')
    def test_get_shows_by_user_id_success(self, db_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        self.mock_curs.fetchall.return_value = [(1, 10, 2, 600, 720)]

        show_db = ShowDB()
        result = show_db.get_shows_by_user_id(5)[0]

        self.assertEqual(result.show_id, 1)
        self.assertEqual(result.movie_event_id, 10)
        self.assertEqual(result.venue_id, 2)
        self.assertEqual(result.start_time, 600)
        self.assertEqual(result.end_time, 720)
        self.mock_curs.execute.assert_called_once()

    @patch('db_functions.show.DatabaseConnection')
    def test_get_shows_by_user_id_no_shows(self, db_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        self.mock_curs.fetchall.return_value = []

        show_db = ShowDB()
        result = show_db.get_shows_by_user_id(5)

        self.assertEqual(result, [])

    @patch('db_functions.show.app_logger')
    @patch('db_functions.show.DatabaseConnection')
    def test_get_shows_by_user_id_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error("Database error")

        show_db = ShowDB()

        with self.assertRaises(sqlite3.Error):
            show_db.get_shows_by_user_id(5)
        logger_mocked.error.assert_called_once()


