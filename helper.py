from data import DataForBooking


def modify_booking_body(key, value):
    body = DataForBooking.CREATE_BOOKING_BODY.copy()
    body[key] = value
    return body
