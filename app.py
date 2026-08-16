from db.connection import DatabaseConnection
from menu.Auth import AuthMenu
from menu.booking import BookMenu
from menu.show import ShowMenu
from menu.venue import VenueMenu
from menu.movie_event import MovieEventMenu

db=DatabaseConnection()
db.get_connection()
db.init_db()

def main_menu(user):
    book_menu = BookMenu()
    while True:
        print("========== SHOWBAAZ ==========")
        print("1. Book Tickets")
        print("2. My Bookings")
        print("3. Booking Status")
        print("4. Cancel Booking")
        print("5. Add Movie/Event")
        print("6. Add Venue")
        print("7. Add Seat")
        print("8. Add Show")
        print("9. Set Show Prices")
        print("10. Logout")
        choice = input("Enter choice: ")
        if choice == "1":
            book_menu.book_tickets(user)
        elif choice == "2":
            book_menu.show_bookings_user_id(user.user_id)
        elif choice == "3":
            book_menu.get_user_booking_status(user.user_id)
        elif choice == "4":
            book_menu.cancel_booking(user)
        elif choice == "5":
            MovieEventMenu.add_movie_event(user)
        elif choice == "6":
            VenueMenu.add_venue(user)
        elif choice == "7":
            VenueMenu.add_seat(user)
        elif choice == "8":
            ShowMenu.add_show(user)
        elif choice == "9":
            ShowMenu.set_show_prices(user)
        elif choice == "10":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

def main():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")
        try:
            choice = int(input("Enter choice: "))
            if choice == 1:
                user=AuthMenu.register()
                if user:
                    main_menu(user)
            elif choice == 2:
                user=AuthMenu.login()
                if user:
                    main_menu(user)
            elif choice == 3:
                db.connection.close()
                break
            else:
                print("Invalid choice")
        except ValueError:
            print("Choice must be an integer.")

if __name__ == "__main__":
    main()