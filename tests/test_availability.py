from lib.availability import Availability
import datetime
import pytest

"""
Availability constructs with start_date and end_date
"""
def tests_availability_constructs():
    id = 1
    start_date = datetime.datetime(2025, 3, 1).date()
    end_date = datetime.datetime(2025, 3, 15).date()
    property_id = 1
    
    availability = Availability(id, start_date, end_date, property_id)
    
    assert availability.id == 1
    assert availability.start_date == start_date
    assert availability.end_date == end_date
    assert availability.property_id == 1


"""
We can format availabilities to strings nicely
"""
def tests_availability_formats_nicely():
    id = 1
    start_date = datetime.datetime(2025, 3, 15).date()
    end_date = datetime.datetime(2025, 3, 20).date()
    property_id = 1
    
    availability = Availability(id, start_date, end_date, property_id)
    assert str(availability) == "Availability(1, 2025-03-15, 2025-03-20, 1)"
    
"""
We can compare two identical availabilities
And have them be equal
"""
def test_availabilities_are_equal():
    id = 1
    start_date = datetime.datetime(2025, 3, 15).date()
    end_date = datetime.datetime(2025, 3, 20).date()
    property_id = 1

    
    availability1 = Availability(id, start_date, end_date, property_id)
    availability2 = Availability(id, start_date, end_date, property_id)

    assert availability1 == availability2


def test_availability_invalid_date_range():
    id = 1
    start_date = datetime.date(2025, 3, 20)
    end_date = datetime.date(2025, 3, 15)  # End date before start date
    property_id = 1
    
    with pytest.raises(ValueError) as e:  # Captures the exception
        Availability(id, start_date, end_date, property_id)
    error_message = str(e.value)  # Gets the error message
    assert error_message == "End date cannot be before start date"  # Verifies the error message