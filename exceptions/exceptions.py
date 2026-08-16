class TicketBookingError(Exception):
    pass

class ValidationError(TicketBookingError):
    pass

class AuthenticationError(TicketBookingError):
    pass

class InvalidShowTimeError(TicketBookingError):
    pass
