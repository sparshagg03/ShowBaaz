from unittest.mock import patch
from unittest import TestCase
from exceptions.exceptions import ValidationError
from models.venue import Venue
from models.seat import Seat
from services.Venue import VenueService


class TestVenueService(TestCase):

    @patch('services.Venue.app_logger')
    @patch('services.Venue.VenueDB')
    def test_add_venue_invalid(self,mocked_get,logger_mocked):
        venue_service = VenueService()
        invalid = [("", ""), ("", "123"), ("ABC", ""), (" ", ""), (" ", "123"), (" ", " "), ("ABC", " "), ("", " ")]
        for name, address in invalid:
            with self.assertRaises(ValidationError):
                venue_service.add_venue(name, address,1)
        self.assertEqual(logger_mocked.error.call_count, 8)

    @patch('services.Venue.app_logger')
    @patch('services.Venue.VenueDB')
    def test_add_venue_already_exists(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_venues_by_user_id.return_value=[Venue(1,"Venue Name","Venue Address",2)]

        venue_service = VenueService()
        with self.assertRaises(ValidationError):
            venue_service.add_venue("Venue Name","Venue Address",2)
        logger_mocked.error.assert_called_once()

    @patch('services.Venue.app_logger')
    @patch('services.Venue.VenueDB')
    def test_add_venue_success(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_venues_by_user_id.return_value = [Venue(1, "Venue Name", "Venue Address", 2)]
        mocked_get.return_value.add_venue.return_value=1

        venue_service = VenueService()
        result=venue_service.add_venue("Venue_Name", "Venue_Address", 2)

        self.assertEqual(result.venue_id,1)
        self.assertEqual(result.venue_name, "Venue_Name")
        self.assertEqual(result.venue_address, "Venue_Address")
        self.assertEqual(result.user_id, 2)
        logger_mocked.info.assert_called_once()

    @patch('services.Venue.VenueDB')
    def test_get_venues_for_movie_event(self, mocked_get):
        mocked_get.return_value.get_venues_for_movie_events.return_value = [Venue(1, "Venue Name", "Venue Address", 2)]

        venue_service = VenueService()
        result=venue_service.get_venues_for_movie_event(1)[0]

        self.assertEqual(result.venue_id,1)
        self.assertEqual(result.venue_name, "Venue Name")
        self.assertEqual(result.venue_address, "Venue Address")
        self.assertEqual(result.user_id, 2)

    @patch('services.Venue.VenueDB')
    def test_get_venues_by_user_id(self, mocked_get):
        mocked_get.return_value.get_venues_by_user_id.return_value = [Venue(1, "Venue Name", "Venue Address", 2)]

        venue_service = VenueService()
        result = venue_service.get_venues_by_user_id(2)[0]

        self.assertEqual(result.venue_id, 1)
        self.assertEqual(result.venue_name, "Venue Name")
        self.assertEqual(result.venue_address, "Venue Address")
        self.assertEqual(result.user_id, 2)

    @patch('services.Venue.app_logger')
    @patch('services.Venue.VenueDB')
    def test_add_seat_invalid(self, mocked_get, logger_mocked):
        venue_service = VenueService()
        invalid = [("", ""), ("", "123"), ("ABC", ""), (" ", ""), (" ", "123"), (" ", " "), ("ABC", " "), ("", " ")]
        for number, category in invalid:
            with self.assertRaises(ValidationError):
                venue_service.add_seat(1,number, category)
        self.assertEqual(logger_mocked.error.call_count, 8)

    @patch('services.Venue.app_logger')
    @patch('services.Venue.VenueDB')
    def test_add_seat_already_exists(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_seats_for_venue.return_value = [Seat(1, "Seat Number", 2,"CATEGORY")]

        venue_service = VenueService()
        with self.assertRaises(ValidationError):
            venue_service.add_seat(2, "Seat Number", "CATEGORY")
        logger_mocked.error.assert_called_once()

    @patch('services.Venue.app_logger')
    @patch('services.Venue.VenueDB')
    def test_add_seat_success(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_seats_for_venue.return_value = [Seat(1, "Seat Number", 2,"CATEGORY")]
        mocked_get.return_value.add_seat.return_value = 2

        venue_service = VenueService()
        result = venue_service.add_seat(2, "Seat_Number", "CATEGORY")

        self.assertEqual(result.seat_id, 2)
        self.assertEqual(result.seat_name, "Seat_Number")
        self.assertEqual(result.venue_id, 2)
        self.assertEqual(result.category, "CATEGORY")
        logger_mocked.info.assert_called_once()









