from lib.property import Property

"""
Property constructs with name, price per night, description, location, image url and user_id
"""


def test_property_constructs():
    property = Property(
        1,
        "Test name",
        150.00,
        "Test description",
        "Test location",
        "https://www.paulboross.com/wp-content/uploads/2021/05/Ainsley-Harriot-980x980.jpeg",
        1,
    )
    assert property.id == 1
    assert property.name == "Test name"
    assert property.price_per_night == 150.00
    assert property.description == "Test description"
    assert property.location == "Test location"
    assert (
        property.image_url
        == "https://www.paulboross.com/wp-content/uploads/2021/05/Ainsley-Harriot-980x980.jpeg"
    )
    assert property.user_id == 1


"""
We can format properties to strings nicely
"""


def test_property_format_nicely():
    property = Property(
        1,
        "Test name",
        150.00,
        "Test description",
        "Test location",
        "https://www.paulboross.com/wp-content/uploads/2021/05/Ainsley-Harriot-980x980.jpeg",
        1,
    )
    assert (
        str(property)
        == "Property(1, Test name, 150.0, Test description, Test location, https://www.paulboross.com/wp-content/uploads/2021/05/Ainsley-Harriot-980x980.jpeg, 1)"
    )


"""
We can compare two identical properties
And have them be equal
"""


def test_properties_are_equal():
    property1 = Property(
        1,
        "Test name",
        150.00,
        "Test description",
        "Test location",
        "https://www.paulboross.com/wp-content/uploads/2021/05/Ainsley-Harriot-980x980.jpeg",
        1,
    )
    property2 = Property(
        1,
        "Test name",
        150.00,
        "Test description",
        "Test location",
        "https://www.paulboross.com/wp-content/uploads/2021/05/Ainsley-Harriot-980x980.jpeg",
        1,
    )
    assert property1 == property2
