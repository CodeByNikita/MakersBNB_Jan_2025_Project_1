from lib.property import Property

"""
Property constructs with name, price per night, description, location and user_id
"""

def test_property_constructs():
    Property = Property(1, "Test name", 150, "Test description", "Test location", "Test user_id")
    assert Property.name == "Test name"
    assert Property.price_per_night == "Test price_per_night"
    assert Property.description == "Test description"
    assert Property.location == "Test location"
    assert Property.user_id == "Test user_id"

"""
We can format artists to strings nicely
"""
def test_property_format_nicely():
    property = Property(1, "Test name", 150, "Test description", "Test location", "Test user_id")
    assert str(property) == "Property(1, Test name, 150, Test description, Test location, Test user_id)"

"""
We can compare two identical properties
And have them be equal
"""
def test_properties_are_equal():
    property1 = Property(1, "Test propertyname", "Test email", 84573248572, "Test password")
    property2 = Property(1, "Test propertyname", "Test email", 84573248572, "Test password")
    assert property1 == property2