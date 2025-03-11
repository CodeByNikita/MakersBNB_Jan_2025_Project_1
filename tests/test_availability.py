from lib.availability import Availability
from datetime import datetime

"""
Availability constructs with start_date and end_date
"""
def tests_availability_constructs():
    id = 1
    start_date = datetime.date(2025, 3, 1)
    end_date = datetime.date(2025, 3, 15)
    property_id = 1
    
    availability = Availability(1, start_date, end_date, property_id)
    
    assert availability.id == 1
    assert availability.start_date == start_date
    assert availability.end_date == end_date
    assert availability.property_id == 1


"""
We can format availabilities to strings nicely
"""
def tests_availability_formats_nicely():
    start_date = datetime.date(2025, 3, 15)
    end_date = datetime.date(2025, 3, 20)
    property_id = 1
    
    availability = Availability(start_date, end_date, property_id)
    assert str(availability) == "Availability(2025-3-15, 2025-3-20, 1)"
    
"""
We can compare two identical availabilities
And have them be equal
"""
def test_availabilities_are_equal():
    start_date = datetime.date(2025, 3, 15)
    end_date = datetime.date(2025, 3, 20)
    property_id = 1

    
    availability1 = Availability(start_date, end_date, property_id)
    availability2 = Availability(start_date, end_date, property_id)

    assert availability1 == availability2