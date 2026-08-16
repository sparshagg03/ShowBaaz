from exceptions.exceptions import InvalidShowTimeError
from datetime import datetime

def format_time(minutes):
    hours = minutes // 60
    minutes = minutes % 60
    return f"{hours:02d}:{minutes:02d}"

def parse_time(time):
    try:
        time_in_format = datetime.strptime(time, "%H:%M")
        return time_in_format.hour * 60 + time_in_format.minute
    except ValueError:
        raise InvalidShowTimeError("Time must be in HH:MM format.")