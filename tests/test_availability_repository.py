"""
Test file for avilability repository class.
"""

from lib.availability import Availability
from lib.availability_repository import AvailabilityRepository
import datetime

"""
Gets all availabilities
"""


def test_get_all_availabilities(db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    repository = AvailabilityRepository(db_connection)
    results = repository.get()

    assert results == [
        Availability(1, datetime.date(2025, 4, 1), datetime.date(2025, 4, 10), 1),
        Availability(2, datetime.date(2025, 5, 1), datetime.date(2025, 5, 10), 2),
        Availability(3, datetime.date(2025, 6, 1), datetime.date(2025, 6, 10), 3),
    ]


"""
Adds availability
"""


def test_add_one_availability(db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    repository = AvailabilityRepository(db_connection)
    start_date = datetime.date(2025, 3, 1)
    end_date = datetime.date(2025, 3, 10)
    property_id = 1

    new_availability = Availability(None, start_date, end_date, property_id)
    repository.add(new_availability)
    results = repository.get()

    assert results == [
        Availability(1, datetime.date(2025, 4, 1), datetime.date(2025, 4, 10), 1),
        Availability(2, datetime.date(2025, 5, 1), datetime.date(2025, 5, 10), 2),
        Availability(3, datetime.date(2025, 6, 1), datetime.date(2025, 6, 10), 3),
        Availability(4, datetime.date(2025, 3, 1), datetime.date(2025, 3, 10), 1),
    ]


"""
Adds multiple availabilities 
"""


def test_add_multiple_availability(db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    repository = AvailabilityRepository(db_connection)

    new_availability_1 = Availability(
        None, datetime.date(2025, 3, 1), datetime.date(2025, 3, 10), 1
    )
    new_availability_2 = Availability(
        None, datetime.date(2025, 3, 1), datetime.date(2025, 3, 10), 2
    )
    repository.add(new_availability_1)
    repository.add(new_availability_2)
    results = repository.get()

    assert results == [
        Availability(1, datetime.date(2025, 4, 1), datetime.date(2025, 4, 10), 1),
        Availability(2, datetime.date(2025, 5, 1), datetime.date(2025, 5, 10), 2),
        Availability(3, datetime.date(2025, 6, 1), datetime.date(2025, 6, 10), 3),
        Availability(4, datetime.date(2025, 3, 1), datetime.date(2025, 3, 10), 1),
        Availability(5, datetime.date(2025, 3, 1), datetime.date(2025, 3, 10), 2),
    ]


"""
Gets availability by availability ID
"""


def test_find_availability_by_availability_id(db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    repository = AvailabilityRepository(db_connection)
    results = repository.find(3)
    assert results == Availability(
        3, datetime.date(2025, 6, 1), datetime.date(2025, 6, 10), 3
    )


"""
Finds availability by property_ID
"""


def test_get_one_availability_with_property_id(db_connection) -> None:
    db_connection.seed("seeds/makersbnb.sql")
    repository = AvailabilityRepository(db_connection)
    results = repository.get_by_property_id(3)
    assert results == [
        Availability(3, datetime.date(2025, 6, 1), datetime.date(2025, 6, 10), 3)
    ]


"""
Finds multiple availability by property_ID with added availabilities
"""


def test_get_multiple_availabilities_with_property_id(db_connection) -> None:
    db_connection.seed("seeds/makersbnb.sql")
    repository = AvailabilityRepository(db_connection)
    new_availability_1 = Availability(
        None, datetime.date(2025, 3, 1), datetime.date(2025, 3, 10), 1
    )
    new_availability_2 = Availability(
        None, datetime.date(2025, 3, 1), datetime.date(2025, 3, 10), 2
    )
    repository.add(new_availability_1)
    repository.add(new_availability_2)
    results = repository.get_by_property_id(2)
    assert results == [
        Availability(2, datetime.date(2025, 5, 1), datetime.date(2025, 5, 10), 2),
        Availability(5, datetime.date(2025, 3, 1), datetime.date(2025, 3, 10), 2),
    ]


"'TO ADD LATER'"

# """
# Updates/Changes an availability
# """
# def test_update_availability(db_connection):
#     db_connection.seed("seeds/makersbnb.sql")
#     repository = AvailabilityRepository(db_connection)
#     id = 3
#     new_start_date = datetime.date(2025, 10, 1)
#     new_end_date = datetime.date(2025, 10, 10)
#     old_availability = repository.find(3)
#     new_availability = old_availability.update(id,new_start_date,new_end_date)
#     assert new_availability.find(3) == [Availability(3, datetime.date(2025, 6, 1), datetime.date(2025, 6, 10), 3)]


# """
# Deletes an availability
# """
# def test_delete_availability(repo):
#     success = repo.delete(1)

#     deleted_availability = repo.find_by_id(1)

#     assert success is True
#     assert deleted_availability is None

# """
# Checks availability
# """

# """
# Checks if the availability dates do not overlap
# """

# """
# Checks if the availability dates overlap
# """
