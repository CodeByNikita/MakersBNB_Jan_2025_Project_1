from lib.booking import Booking
from datetime import datetime

"""
Booking constructs with start_date, end_date, property_id
"""
def test_booking_constructs():
    
    start_date = datetime(2025, 3, 15).date()
    end_date = datetime(2025, 3, 20).date()
    property_id = 1
    user_id = 1
    
    booking = Booking(1, start_date, end_date, property_id, user_id)
    
    assert booking.property_id == property_id
    assert booking.start_date == start_date
    assert booking.end_date == end_date
    assert booking.user_id == user_id
    assert booking.status == 'pending'

"""
We can format bookings to strings nicely
"""
def test_booking_formats_nicely():
    id = 1
    start_date = datetime(2025, 3, 15).date()
    end_date = datetime(2025, 3, 20).date()
    property_id = 1
    user_id = 1
    
    booking = Booking(id, start_date, end_date, property_id, user_id)
    assert str(booking) == "Booking(1, 2025-03-15, 2025-03-20, 1, 1, pending)"

"""
We can compare two identical bookings
And have them be equal
"""
def test_users_are_equal():
    start_date = datetime(2025, 3, 15).date()
    end_date = datetime(2025, 3, 20).date()
    property_id = 1
    user_id = 1
    
    booking1 = Booking(None, start_date, end_date, property_id, user_id)
    booking2 = Booking(None, start_date, end_date, property_id, user_id)

    assert booking1 == booking2