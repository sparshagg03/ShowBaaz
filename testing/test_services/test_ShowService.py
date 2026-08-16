from unittest.mock import patch
from unittest import TestCase
from exceptions.exceptions import ValidationError, InvalidShowTimeError
from models.show import Show
from services.Show import ShowService


class TestShowService(TestCase):

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_add_show_invalid_time(self, mocked_get, logger_mocked):
        show_service = ShowService()

        invalid = [("", "12:00"),("12:00", ""),(" ", "12:00"),("12:00", " "),]

        for start_time, end_time in invalid:
            show = Show(1, 2, 3, start_time, end_time)
            with self.assertRaises(InvalidShowTimeError):
                show_service.add_show(show)
        self.assertEqual(logger_mocked.error.call_count, 4)

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_add_show_start_time_after_end_time(self, mocked_get, logger_mocked):
        show_service = ShowService()

        show = Show(1, 2, 3, "14:00", "12:00")

        with self.assertRaises(InvalidShowTimeError):
            show_service.add_show(show)
        logger_mocked.error.assert_called_once()

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_add_show_same_start_and_end_time(self, mocked_get, logger_mocked):
        show_service = ShowService()

        show = Show(1, 2, 3, "12:00", "12:00")

        with self.assertRaises(InvalidShowTimeError):
            show_service.add_show(show)

        logger_mocked.error.assert_called_once()

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_add_show_invalid_time_format(self, mocked_get, logger_mocked):
        show_service = ShowService()

        invalid = [("abc", "12:00"),("12:00", "abc"),("2:00", "12:00"),("12:00", "25:00"),("12:60", "14:00"),]

        for start_time, end_time in invalid:
            show = Show(1, 2, 3, start_time, end_time)
            with self.assertRaises(InvalidShowTimeError):
                show_service.add_show(show)

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_add_show_overlapping(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_overlapping_show.return_value = \
            Show(1, 2, 3, 600, 720)

        show_service = ShowService()
        show = Show(1, 2, 3, "10:00", "12:00")

        with self.assertRaises(InvalidShowTimeError):
            show_service.add_show(show)
        logger_mocked.error.assert_called_once()

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_add_show_success(self, mocked_get, logger_mocked):
        mocked_get.return_value.get_overlapping_show.return_value = None
        mocked_get.return_value.add_show.return_value = 5

        show_service = ShowService()
        show = Show(1, 2, 3, "10:30", "12:00")
        result = show_service.add_show(show)

        self.assertEqual(result.show_id, 5)
        self.assertEqual(result.start_time, 630)
        self.assertEqual(result.end_time, 720)
        mocked_get.return_value.get_overlapping_show.assert_called_once_with(show)
        mocked_get.return_value.add_show.assert_called_once_with(show)
        logger_mocked.info.assert_called_once()

    @patch('services.Show.ShowDB')
    def test_get_shows_by_event_id_and_venue_id(self, mocked_get):
        mocked_get.return_value.get_shows_by_event_id_and_venue_id.return_value = [Show(1, 2, 3, 600, 720)]

        show_service = ShowService()
        result = show_service.get_shows_by_event_id_and_venue_id(2, 3)[0]

        self.assertEqual(result.show_id, 1)
        self.assertEqual(result.movie_event_id, 2)
        self.assertEqual(result.venue_id, 3)
        mocked_get.return_value.get_shows_by_event_id_and_venue_id.assert_called_once_with(2, 3)

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_set_show_price_invalid_category(self, mocked_get,logger_mocked):
        show_service = ShowService()
        invalid_categories = ["", " "]

        for category in invalid_categories:
            with self.assertRaises(ValidationError):
                show_service.set_show_price(1, category, 100)
        mocked_get.return_value.set_show_price.assert_not_called()
        self.assertEqual(logger_mocked.error.call_count, 2)

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_set_show_price_invalid_price(self, mocked_get,logger_mocked):
        show_service = ShowService()
        invalid_prices = [0, -1, -100]

        for price in invalid_prices:
            with self.assertRaises(ValidationError):
                show_service.set_show_price(1, "Gold", price)
        mocked_get.return_value.set_show_price.assert_not_called()
        self.assertEqual(logger_mocked.error.call_count, 3)

    @patch('services.Show.app_logger')
    @patch('services.Show.ShowDB')
    def test_set_show_price_success(self, mocked_get,logger_mocked):
        show_service = ShowService()
        show_service.set_show_price(1, "Gold", 500)

        mocked_get.return_value.set_show_price.assert_called_once_with(1, "Gold", 500)
        mocked_get.return_value.conn.commit.assert_called_once()

    @patch('services.Show.ShowDB')
    def test_get_shows_by_user_id(self,mocked_get):
        mocked_get.return_value.get_shows_by_user_id.return_value = [Show(1, 2, 3, 600, 720)]

        show_service = ShowService()
        result=show_service.get_shows_by_user_id(1)[0]

        self.assertEqual(result.show_id, 1)
        self.assertEqual(result.movie_event_id, 2)
        self.assertEqual(result.venue_id, 3)
        self.assertEqual(result.start_time, 600)
        self.assertEqual(result.end_time, 720)

    @patch('services.Show.ShowDB')
    def test_get_seat_categories_for_show(self, mocked_get):
        mocked_get.return_value.get_seat_categories_for_show.return_value = ["BASIC"]

        show_service = ShowService()
        result = show_service.get_seat_categories_for_show(1)[0]

        self.assertEqual(result, "BASIC")

