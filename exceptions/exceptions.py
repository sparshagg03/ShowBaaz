class TicketBookingError(Exception):
    pass

class ValidationError(TicketBookingError):
    pass

class AuthenticationError(TicketBookingError):
    pass

class MovieEventNotFoundError(TicketBookingError):
    pass

class ShowNotFoundError(TicketBookingError):
    pass

class VenueNotFoundError(TicketBookingError):
    pass

class InvalidShowTimeError(TicketBookingError):
    pass

class DatabaseConnectionError(TicketBookingError):
    pass