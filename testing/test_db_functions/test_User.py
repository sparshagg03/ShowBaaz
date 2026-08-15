import sqlite3
from unittest import TestCase
from unittest.mock import patch,Mock
from db_functions.User import UserDB
from models.user import User

class TestUserDB(TestCase):
    def setUp(self):
        self.mock_con=Mock()
        self.mock_curs=Mock()

    @patch('db_functions.User.app_logger')
    @patch('db_functions.User.DatabaseConnection')
    def test_create_user_query(self,db_mock,logger_mock):
        db_mock.return_value.get_connection.return_value=self.mock_con
        self.mock_con.cursor.return_value=self.mock_curs
        self.mock_curs.lastrowid=1
        user=User(1,"usernmae","password")
        userdb=UserDB()
        result=userdb.create_user(user)
        self.mock_curs.execute.assert_called_once_with("insert into users(username,password) values (?,?)",(user.username,user.password))
        self.mock_con.commit.assert_called_once()
        self.assertEqual(result,1)
        logger_mock.info.assert_called_once()

    @patch('db_functions.User.app_logger')
    @patch('db_functions.User.DatabaseConnection')
    def test_create_user_error(self,db_mocked,logger_mock):
        db_mocked.return_value.get_connection.return_value=self.mock_con
        self.mock_con.cursor.return_value=self.mock_curs
        self.mock_curs.execute.side_effect=sqlite3.Error("Database Error")
        userdb=UserDB()
        user = User(1, "usernmae", "password")
        with self.assertRaises(sqlite3.Error):
            userdb.create_user(user)
        logger_mock.error.assert_called_once()

    @patch('db_functions.User.app_logger')
    @patch('db_functions.User.DatabaseConnection')
    def test_get_user_by_username_query(self,db_mocked,logger_mock):
        db_mocked.return_value.get_connection.return_value=self.mock_con
        self.mock_con.cursor.return_value=self.mock_curs
        self.mock_curs.fetchone.side_effect=[(1,"username","password"),None]
        userdb=UserDB()
        result=userdb.get_user_by_username("username")
        self.assertEqual(result.user_id,1)
        self.assertEqual(result.username,"username")
        self.assertEqual(result.password,"password")

        result1=userdb.get_user_by_username("username")
        self.assertEqual(result1,None)

        logger_mock.warning.assert_called_once()
        logger_mock.info.assert_called_once()

    @patch('db_functions.User.app_logger')
    @patch('db_functions.User.DatabaseConnection')
    def test_get_user_by_username_error(self,db_mocked,logger_mock):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchone.side_effect=sqlite3.Error("Database Error")
        userdb=UserDB()
        with self.assertRaises(sqlite3.Error):
            userdb.get_user_by_username("username")
        logger_mock.error.assert_called_once()

    @patch('db_functions.User.app_logger')
    @patch('db_functions.User.DatabaseConnection')
    def test_get_user_by_userid_query(self, db_mocked,logger_mock):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchone.side_effect = [(1, "username", "password"), None]
        userdb = UserDB()
        result = userdb.get_user_by_user_id(1)
        self.assertEqual(result.user_id, 1)
        self.assertEqual(result.username, "username")
        self.assertEqual(result.password, "password")

        result1 = userdb.get_user_by_user_id(1)
        self.assertEqual(result1, None)

        logger_mock.warning.assert_called_once()
        logger_mock.info.assert_called_once()

    @patch('db_functions.User.app_logger')
    @patch('db_functions.User.DatabaseConnection')
    def test_get_user_by_userid_error(self, db_mocked,logger_mock):
        db_mocked.return_value.get_connection.return_value = self.mock_con
        self.mock_con.cursor.return_value = self.mock_curs
        self.mock_curs.fetchone.side_effect = sqlite3.Error("Database Error")
        userdb = UserDB()
        with self.assertRaises(sqlite3.Error):
            userdb.get_user_by_user_id(1)
        logger_mock.error.assert_called_once()

