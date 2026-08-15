from exceptions.exceptions import ValidationError,AuthenticationError
from services.Auth import AuthService

auth_service = AuthService()

class AuthMenu:
    @staticmethod
    def register():
        username = input("Username: ")
        password = input("Password: ")
        try:
            user=auth_service.register_user(username,password)
            print("Registration successful!")
            return user
        except ValidationError as error:
            print(f"Registration failed: {error}")
        except AuthenticationError as error:
            print(f"Registration failed: {error}")

    @staticmethod
    def login():
        username = input("Username: ")
        password = input("Password: ")
        try:
            user=auth_service.login(username,password)
            print(f"Welcome, {user.username}!")
            return user
        except ValidationError as error:
            print(f"Login failed: {error}")
        except AuthenticationError as error:
            print(f"Login failed: {error}")