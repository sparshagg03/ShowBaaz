from unittest.mock import patch
from unittest import TestCase
import sqlite3
from exceptions.exceptions import ValidationError
from models.booking import Booking
from models.seat import Seat
from services.Booking import BookingService


class TestBookingService(TestCase):

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_create_booking_invalid_no_seats(self, show_mocked, booking_mocked, logger_mocked):
        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.create_booking(1, 1, [])
        show_mocked.return_value.get_available_seats_by_show_id.assert_not_called()
        booking_mocked.return_value.create_booking.assert_not_called()
        logger_mocked.error.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_create_booking_duplicate_seats(self, show_mocked, booking_mocked, logger_mocked):
        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.create_booking(1, 1, [1, 1])
        show_mocked.return_value.get_available_seats_by_show_id.assert_not_called()
        booking_mocked.return_value.create_booking.assert_not_called()
        logger_mocked.error.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_create_booking_invalid_seat(self, show_mocked, booking_mocked, logger_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR")]

        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.create_booking(1, 1, [2])
        booking_mocked.return_value.create_booking.assert_not_called()
        logger_mocked.error.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_create_booking_price_not_available(self, show_mocked, booking_mocked, logger_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR")]
        booking_mocked.return_value.get_price_by_seat_category.return_value = None

        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.create_booking(1, 1, [1])
        booking_mocked.return_value.create_booking.assert_not_called()
        logger_mocked.error.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_create_booking_success(self, show_mocked, booking_mocked, logger_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR"),Seat(2, "A2", 1, "REGULAR")]
        booking_mocked.return_value.get_price_by_seat_category.return_value = 100
        booking_mocked.return_value.create_booking.return_value = 10

        booking_service = BookingService()

        result = booking_service.create_booking(1, 1, [1, 2])

        self.assertEqual(result.booking_id, 10)
        self.assertEqual(result.user_id, 1)
        self.assertEqual(result.show_id, 1)
        self.assertEqual(result.status, "CONFIRMED")
        self.assertEqual(result.total_amount, 200)

        booking_mocked.return_value.create_booking.assert_called_once()
        self.assertEqual(booking_mocked.return_value.add_booking_seat.call_count,2)
        booking_mocked.return_value.conn.commit.assert_called_once()
        logger_mocked.info.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_create_booking_different_prices(self, show_mocked, booking_mocked, logger_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR"),Seat(2, "A2", 1, "VIP")]
        booking_mocked.return_value.get_price_by_seat_category.side_effect = [100,200]
        booking_mocked.return_value.create_booking.return_value = 5

        booking_service = BookingService()
        result = booking_service.create_booking(1, 1, [1, 2])

        self.assertEqual(result.total_amount, 300)
        self.assertEqual(result.booking_id, 5)
        booking_mocked.return_value.conn.commit.assert_called_once()
        logger_mocked.info.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_create_booking_database_error(self, show_mocked, booking_mocked, logger_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR")]
        booking_mocked.return_value.get_price_by_seat_category.return_value = 100
        booking_mocked.return_value.create_booking.side_effect = sqlite3.Error()

        booking_service = BookingService()

        with self.assertRaises(sqlite3.Error):
            booking_service.create_booking(1, 1, [1])
        booking_mocked.return_value.conn.rollback.assert_called_once()
        logger_mocked.error.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_suggest_seats_invalid_number(self, show_mocked, booking_mocked, logger_mocked):
        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.suggest_seats(1, 0)
        with self.assertRaises(ValidationError):
            booking_service.suggest_seats(1, -1)
        show_mocked.return_value.get_available_seats_by_show_id.assert_not_called()

    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_suggest_seats_not_enough_seats(self, show_mocked, booking_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR"),Seat(2, "A2", 1, "REGULAR")]

        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.suggest_seats(1, 3)

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_suggest_seats_success(self, show_mocked, booking_mocked, logger_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR"),Seat(2, "A2", 1, "REGULAR"),Seat(3, "A3", 1, "REGULAR")]

        booking_service = BookingService()
        result = booking_service.suggest_seats(1, 2)

        self.assertEqual(result, [1, 2])
        logger_mocked.info.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_suggest_seats_finds_group_after_gap(self, show_mocked, booking_mocked, logger_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR"),Seat(3, "A3", 1, "REGULAR"),Seat(4, "A4", 1, "REGULAR")]

        booking_service = BookingService()
        result = booking_service.suggest_seats(1, 2)

        self.assertEqual(result, [3, 4])
        logger_mocked.info.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_suggest_seats_no_consecutive_seats(self, show_mocked, booking_mocked, logger_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR"),Seat(3, "A3", 1, "REGULAR"),Seat(5, "A5", 1, "REGULAR")]

        booking_service = BookingService()
        result = booking_service.suggest_seats(1, 2)

        self.assertEqual(result, [1, 3])
        logger_mocked.info.assert_called_once()

    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_show_seat_map(self, show_mocked, booking_mocked):
        show_mocked.return_value.get_available_seats_by_show_id.return_value = [Seat(1, "A1", 1, "REGULAR"),Seat(2, "A2", 1, "VIP")]

        booking_service = BookingService()
        result = booking_service.show_seat_map(1)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].seat_id, 1)
        self.assertEqual(result[0].seat_name, "A1")
        self.assertEqual(result[0].category, "REGULAR")
        self.assertEqual(result[1].seat_id, 2)
        self.assertEqual(result[1].seat_name, "A2")
        self.assertEqual(result[1].category, "VIP")

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_get_user_bookings_success(self, show_mocked, booking_mocked, logger_mocked):
        booking_mocked.return_value.get_bookings_by_user_id.return_value = [Booking(1, 2, 3, "CONFIRMED", 500),Booking(2, 2, 4, "CONFIRMED", 300)]

        booking_service = BookingService()
        result = booking_service.get_user_bookings(2)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].booking_id, 1)
        self.assertEqual(result[0].user_id, 2)
        self.assertEqual(result[0].show_id, 3)
        self.assertEqual(result[0].status, "CONFIRMED")
        self.assertEqual(result[0].total_amount, 500)
        logger_mocked.info.assert_called_once()


    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_get_user_bookings_not_available(self, show_mocked, booking_mocked, logger_mocked):
        booking_mocked.return_value.get_bookings_by_user_id.return_value = None

        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.get_user_bookings(2)
        logger_mocked.error.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_get_booking_status_success(self, show_mocked, booking_mocked, logger_mocked):
        booking_mocked.return_value.get_booking_by_booking_id.return_value = \
            Booking(1, 2, 3, "CONFIRMED", 500)

        booking_service = BookingService()
        result = booking_service.get_booking_status(1)

        self.assertEqual(result, "CONFIRMED")
        logger_mocked.info.assert_called_once()


    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_get_booking_status_not_available(self, show_mocked, booking_mocked, logger_mocked):
        booking_mocked.return_value.get_booking_by_booking_id.return_value = None

        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.get_booking_status(999)
        logger_mocked.error.assert_called_once()

    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_cancel_booking_success(self, show_mocked, booking_mocked, logger_mocked):
        booking_mocked.return_value.get_booking_by_booking_id.return_value = \
            Booking(1, 2, 3, "CONFIRMED", 500)

        booking_service = BookingService()
        result = booking_service.cancel_booking(1)

        self.assertEqual(result,None)
        booking_mocked.return_value.update_booking_status.assert_called_once_with(1, "CANCELLED")
        booking_mocked.return_value.delete_booked_seats.assert_called_once_with(1)
        booking_mocked.return_value.conn.commit.assert_called_once()
        logger_mocked.info.assert_called_once()


    @patch('services.Booking.app_logger')
    @patch('services.Booking.BookingDB')
    @patch('services.Booking.ShowDB')
    def test_cancel_booking_already_cancelled(self, show_mocked, booking_mocked, logger_mocked):
        booking_mocked.return_value.get_booking_by_booking_id.return_value = \
            Booking(1, 2, 3, "CANCELLED", 500)

        booking_service = BookingService()

        with self.assertRaises(ValidationError):
            booking_service.cancel_booking(1)
        booking_mocked.return_value.update_booking_status.assert_not_called()
        booking_mocked.return_value.delete_booked_seats.assert_not_called()
        booking_mocked.return_value.conn.commit.assert_not_called()
        logger_mocked.error.assert_called_once()