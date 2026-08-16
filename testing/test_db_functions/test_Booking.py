import sqlite3
from unittest import TestCase
from unittest.mock import patch,Mock
from db_functions.Booking import BookingDB
from models.booking import Booking

class TestBooking(TestCase):
    def setUp(self):
        self.mock_con=Mock()
        self.mock_curs=Mock()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_create_booking_query(self,db_mocked,logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.lastrowid=1

        book_db=BookingDB()
        booking=Booking(None,1,2,"STATUS",100)

        result=book_db.create_booking(booking)

        self.mock_curs.execute.assert_called_once()
        self.assertEqual(result,1)
        logger_mocked.debug.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_create_booking_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        book_db = BookingDB()
        booking = Booking(None, 1, 2, "STATUS", 100)

        with self.assertRaises(sqlite3.Error):
            book_db.create_booking(booking)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_get_bookings_by_user_id_query(self,db_mocked,logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchall.side_effect=[[(1,2,3,"STATUS",100)],[]]

        book_db=BookingDB()
        result=book_db.get_bookings_by_user_id(1)[0]
        result1=book_db.get_bookings_by_user_id(1)

        self.assertEqual(result.booking_id,1)
        self.assertEqual(result.user_id,2)
        self.assertEqual(result.show_id,3)
        self.assertEqual(result.status,"STATUS")
        self.assertEqual(result.total_amount,100)
        self.assertEqual(result1,[])
        self.assertEqual(logger_mocked.debug.call_count,2)

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_get_bookings_by_user_id_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        book_db = BookingDB()
        with self.assertRaises(sqlite3.Error):
            book_db.get_bookings_by_user_id(1)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_get_booking_by_booking_id_query(self,db_mocked,logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchone.side_effect=[(1,2,3,"STATUS",100),None]

        book_db=BookingDB()
        result=book_db.get_booking_by_booking_id(1)
        result1=book_db.get_booking_by_booking_id(1)

        self.assertEqual(result.booking_id,1)
        self.assertEqual(result.user_id,2)
        self.assertEqual(result.show_id,3)
        self.assertEqual(result.status,"STATUS")
        self.assertEqual(result.total_amount,100)
        self.assertEqual(result1,None)
        self.assertEqual(logger_mocked.debug.call_count,2)

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_get_booking_by_booking_id_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        book_db = BookingDB()
        with self.assertRaises(sqlite3.Error):
            book_db.get_booking_by_booking_id(1)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_add_booking_seat_query(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        book_db = BookingDB()
        result = book_db.add_booking_seat(1,2,3)

        self.mock_curs.execute.assert_called_once()
        self.assertEqual(result, None)
        logger_mocked.debug.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_add_booking_seat_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        book_db = BookingDB()

        with self.assertRaises(sqlite3.Error):
            book_db.add_booking_seat(1, 2, 3)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_get_price_by_seat_category_query(self,db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchone.return_value = (100,)

        book_db = BookingDB()
        result = book_db.get_price_by_seat_category(1,"CATEGORY")

        self.mock_curs.execute.assert_called_once()
        self.assertEqual(result,100)

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_get_price_by_seat_category_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        book_db = BookingDB()

        with self.assertRaises(sqlite3.Error):
            book_db.get_price_by_seat_category(1,"CATEGORY")

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_delete_booked_seats_query(self,db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        book_db = BookingDB()
        book_db.delete_booked_seats(1)

        self.mock_curs.execute.assert_called_once()
        logger_mocked.info.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_delete_booked_seats_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        book_db = BookingDB()
        with self.assertRaises(sqlite3.Error):
            book_db.delete_booked_seats(1)
        logger_mocked.error.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_update_booking_status_query(self,db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs

        book_db = BookingDB()
        book_db.update_booking_status(1,"STATUS")

        self.mock_curs.execute.assert_called_once()
        logger_mocked.debug.assert_called_once()

    @patch('db_functions.Booking.app_logger')
    @patch('db_functions.Booking.DatabaseConnection')
    def test_update_booking_status_error(self, db_mocked, logger_mocked):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.execute.side_effect = sqlite3.Error()

        book_db = BookingDB()
        with self.assertRaises(sqlite3.Error):
            book_db.update_booking_status(1, "STATUS")
        logger_mocked.error.assert_called_once()



