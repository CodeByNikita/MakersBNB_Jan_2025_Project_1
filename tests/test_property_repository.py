"""
Test file for Property repository class.
"""

from lib.property import Property
from lib.property_repository import PropertyRepository


def test_get_all_properties(db_connection) -> None:
    """
    Test getting all properties from the database.

    This should return a list of properties.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = PropertyRepository(db_connection)
    results = repository.get()
    assert results == [
        Property(
            1,
            "Cool Place1",
            100.00,
            "Fantastic place",
            "Nottingham",
            "https://www.placecats.com/bella/300/200",
            1,
        ),
        Property(
            2,
            "Cool Place2",
            200.00,
            "Really Fantastic place",
            "London",
            "https://www.placecats.com/neo_banana/300/200",
            2,
        ),
        Property(
            3,
            "Cool Place3",
            300.00,
            "Really really Fantastic place",
            "Manchester",
            "https://placecats.com/millie/300/200",
            3,
        ),
    ]


def test_add_single_property(db_connection) -> None:
    """
    Tests adding a single property to the database.

    When one property is added, their information should be accessible via the database
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = PropertyRepository(db_connection)
    property_1 = Property(
        None,
        "Another Place",
        200.00,
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    repository.add(property_1)
    results = repository.get()
    assert results == [
        Property(
            1,
            "Cool Place1",
            100.00,
            "Fantastic place",
            "Nottingham",
            "https://www.placecats.com/bella/300/200",
            1,
        ),
        Property(
            2,
            "Cool Place2",
            200.00,
            "Really Fantastic place",
            "London",
            "https://www.placecats.com/neo_banana/300/200",
            2,
        ),
        Property(
            3,
            "Cool Place3",
            300.00,
            "Really really Fantastic place",
            "Manchester",
            "https://placecats.com/millie/300/200",
            3,
        ),
        Property(
            4,
            "Another Place",
            200.00,
            "It's another place to stay",
            "Marseille",
            "https://placecats.com/millie_neo/300/200",
            1,
        ),
    ]


def test_add_multiple_properties(db_connection) -> None:
    """
    Test adding multiple properties to the database.

    When multiple properties are added, their information should be accessible.
    Their information should not be overwritten.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = PropertyRepository(db_connection)
    property_1 = Property(
        None,
        "Another Place",
        200.00,
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    property_2 = Property(
        None,
        "A different house",
        500.00,
        "It's yet another place to stay",
        "Edinburgh",
        "https://placecats.com/millie_neo/700/800",
        2,
    )
    repository.add(property_1)
    repository.add(property_2)
    results = repository.get()
    assert results == [
        Property(
            1,
            "Cool Place1",
            100.00,
            "Fantastic place",
            "Nottingham",
            "https://www.placecats.com/bella/300/200",
            1,
        ),
        Property(
            2,
            "Cool Place2",
            200.00,
            "Really Fantastic place",
            "London",
            "https://www.placecats.com/neo_banana/300/200",
            2,
        ),
        Property(
            3,
            "Cool Place3",
            300.00,
            "Really really Fantastic place",
            "Manchester",
            "https://placecats.com/millie/300/200",
            3,
        ),
        Property(
            4,
            "Another Place",
            200.00,
            "It's another place to stay",
            "Marseille",
            "https://placecats.com/millie_neo/300/200",
            1,
        ),
        Property(
            5,
            "A different house",
            500.00,
            "It's yet another place to stay",
            "Edinburgh",
            "https://placecats.com/millie_neo/700/800",
            2,
        ),
    ]


def test_find_one_property(db_connection) -> None:
    """Test that we can find a property by ID in the database."""
    db_connection.seed("seeds/makersbnb.sql")
    repository = PropertyRepository(db_connection)
    results = repository.find(2)
    assert results == Property(
        2,
        "Cool Place2",
        200.00,
        "Really Fantastic place",
        "London",
        "https://www.placecats.com/neo_banana/300/200",
        2,
    )


def test_valid_property_name_is_valid(db_connection) -> None:
    """
    Test only valid property names are added to the database.

    valid names should only contain alphanumeric characters and dashes
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = PropertyRepository(db_connection)
    property_1 = Property(
        None,
        "Another Place",
        200.00,
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    results = repository.validate_name(property_1)
    assert results == True


def test_invalid_property_name_is_invalid(db_connection) -> None:
    """
    Test only valid property names are added to the database.

    valid names should only contain alphanumeric characters and dashes
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = PropertyRepository(db_connection)
    property_1 = Property(
        None,
        "        ",
        200.00,
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    property_2 = Property(
        None,
        "!!!!!!",
        200.00,
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    property_3 = Property(
        None,
        "",
        200.00,
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    results_1 = repository.validate_name(property_1)
    assert results_1 == False
    results_2 = repository.validate_name(property_2)
    assert results_2 == False
    results_3 = repository.validate_name(property_3)
    assert results_3 == False


def test_valid_property_price_is_valid(db_connection) -> None:
    """
    Test only valid property prices are added to the database.

    valid prices should be numbers above zero.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = PropertyRepository(db_connection)
    property_1 = Property(
        None,
        "Another Place",
        200.00,
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    results = repository.validate_price(property_1)
    assert results == True


def test_invalid_property_price_is_invalid(db_connection) -> None:
    """
    Test only valid property prices are added to the database.

    valid prices should be numbers above zero.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = PropertyRepository(db_connection)
    property_1 = Property(
        None,
        "Another Place",
        -20000,
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    property_2 = Property(
        None,
        "Another Place",
        "200.00",
        "It's another place to stay",
        "Marseille",
        "https://placecats.com/millie_neo/300/200",
        1,
    )
    results_1 = repository.validate_price(property_1)
    assert results_1 == False
    results_2 = repository.validate_price(property_2)
    assert results_2 == False
