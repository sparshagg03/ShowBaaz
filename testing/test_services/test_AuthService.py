import unittest
from services.Auth import AuthService
from unittest.mock import patch,Mock
from exceptions.exceptions import ValidationError,AuthenticationError
from models.user import User

class TestAuthService(unittest.TestCase):

    @patch('services.Auth.app_logger')
    @patch('services.Auth.UserDB')
    def test_register_none(self,mocked_get,logger_mocked):
        auth = AuthService()
        mocked_get.return_value.get_user_by_username.return_value=None
        mocked_get.return_value.create_user.return_value=1
        #mocked_get.get_user_by_username.assert_called_once_with("ABC")
        #mocked_get.create_user.assert_called_once()
        self.assertEqual(auth.register_user("ABC","123").user_id,1)
        logger_mocked.info.assert_called_once()

    @patch('services.Auth.app_logger')
    def test_register_invalid(self,logger_mocked):
        auth = AuthService()
        invalid=[("",""),("","123"),("ABC",""),(" ",""),(" ","123"),(" "," "),("ABC"," "),(""," ")]
        for username,password in invalid:
            with self.assertRaisesRegex(ValidationError,"Username or Password can not be empty"):
                auth.register_user(username,password)
        self.assertEqual(logger_mocked.error.call_count,8)

    @patch('services.Auth.app_logger')
    @patch('services.Auth.UserDB')
    def test_register_exists(self,mocked_get,logger_mocked):
        auth = AuthService()
        mocked_get.return_value.get_user_by_username.return_value="ABC"
        with self.assertRaises(AuthenticationError):
            auth.register_user("ABC","123")
        logger_mocked.error.assert_called_once()

    @patch('services.Auth.app_logger')
    def test_login_invalid(self,logger_mocked):
        auth = AuthService()
        invalid = [("", ""), ("", "123"), ("ABC", ""), (" ", ""), (" ", "123"), (" ", " "), ("ABC", " "), ("", " ")]
        for username, password in invalid:
            with self.assertRaisesRegex(ValidationError, "Username or Password can not be empty"):
                auth.login(username, password)
        self.assertEqual(logger_mocked.error.call_count, 8)

    @patch('services.Auth.app_logger')
    @patch('services.Auth.UserDB')
    def test_login_user_not_valid(self,mocked_get,logger_mocked):
        auth = AuthService()
        mocked_get.return_value.get_user_by_username.side_effect=[None,User(1,"ABC","456")]

        with self.assertRaises(ValidationError):
            auth.login("ABC","123")
        with self.assertRaises(AuthenticationError):
            auth.login("ABC","123")
        self.assertEqual(logger_mocked.error.call_count, 2)


    @patch('services.Auth.app_logger')
    @patch('services.Auth.UserDB')
    def test_login_user_valid(self,mocked_get,logger_mocked):
        auth = AuthService()
        mocked_get.return_value.get_user_by_username.return_value=User(1,"ABC","123")
        result = auth.login("ABC","123")
        self.assertEqual(result.user_id,1)
        self.assertEqual(result.username,"ABC")
        self.assertEqual(result.password,"123")
        logger_mocked.info.assert_called_once()





