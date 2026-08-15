from db_functions.User import UserDB
from models.user import User
from exceptions.exceptions import ValidationError,AuthenticationError
from logger.logger import app_logger

class AuthService:
    def __init__(self):
        self.user_db=UserDB()

    def register_user(self,username,password):
        try:
            if not username or not password or username.isspace() or password.isspace():
                raise ValidationError("Username or Password can not be empty")

            if self.user_db.get_user_by_username(username) is None:
                #hash_password
                user=User(None,username,password)
                user.user_id=self.user_db.create_user(user)
                app_logger.info(f"Registered {username}")
                return user
            else:
                raise AuthenticationError(f"Username {username} already exists")
        except ValidationError as e:
            app_logger.error(str(e))
            raise
        except AuthenticationError as e:
            app_logger.error(str(e))
            raise

    def login(self,username,password):
        try:
            if not username or not password or username.isspace() or password.isspace():
                raise ValidationError("Username or Password can not be empty")
            user=self.user_db.get_user_by_username(username)
            if user is None:
                raise ValidationError("User not found")
            elif user.password != password:
                raise AuthenticationError("Password doesn't match")
            else:
                app_logger.info(f"Logged in {username}")
                return user
        except ValidationError as e:
            app_logger.error(str(e))
            raise
        except AuthenticationError as e:
            app_logger.error(str(e))
            raise

