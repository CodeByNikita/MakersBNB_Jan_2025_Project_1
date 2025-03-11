from lib.booking import Booking
from datetime import datetime

"""
Booking constructs with start_date, end_date, property_id
"""
def test_booking_constructs():
    start_date = datetime.date(2025, 3, 15)
    end_date = datetime.date(2025, 3, 20)
    property_id = 1
    
    booking = Booking(start_date, end_date, property_id,)
    
    assert booking.property_id == property_id
    assert booking.start_date == start_date
    assert booking.end_date == end_date
    assert booking.status == 'pending'

"""
We can format bookings to strings nicely
"""
def test_booking_formats_nicely():
    start_date = datetime.date(2025, 3, 15)
    end_date = datetime.date(2025, 3, 20)
    property_id = 1
    
    booking = Booking(property_id, start_date, end_date)
    assert str(booking) == "Booking(1, 2025-3-15, 2025-3-20, 1)"

"""
We can compare two identical bookings
And have them be equal
"""
def test_users_are_equal():
    start_date = datetime.date(2025, 3, 15)
    end_date = datetime.date(2025, 3, 20)
    property_id = 1
    
    booking1 = Booking(property_id, start_date, end_date)
    booking2 = Booking(property_id, start_date, end_date)

    assert booking1 == booking2