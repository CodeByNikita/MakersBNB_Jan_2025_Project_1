from lib.availability import Availability
from datetime import datetime

"""
Availability constructs with start_date and end_date
"""
def tests_availability_constructs():
    start_date = datetime.date(2025, 3, 1)
    end_date = datetime.date(2025, 3, 15)
    property_id = 1
    status = 
    
    availability = Availability(start_date, end_date, property_id)
    
    assert availability.start_date == start_date
    assert availability.end_date == end_date
    assert availability.property_id == 1


"""
We can format availabilities to strings nicely
"""

"""
We can compare two identical availabilities
And have them be equal
"""