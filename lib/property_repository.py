"""File for PropertyRepository class."""

import re

from lib.property import Property


class PropertyRepository:
    def __init__(self, connection) -> None:
        """Initialises PropertyRepository class."""
        self._connection = connection

    def get(self) -> list[Property] | None:
        """
        Get all properties from the database.

        This method returns a list of property objects
        """
        properties = []
        rows = self._connection.execute("SELECT * FROM properties;")
        for row in rows:
            property = Property(
                row["id"],
                row["name"],
                row["price_per_night"],
                row["description"],
                row["location"],
                row["image_url"],
                row["user_id"],
                row.get("bedrooms", 1),
                row.get("bathrooms", 1),
                row.get("max_guests", 2),
            )
            properties.append(property)
        return properties

    def find(self, id: int) -> object | None:
        """
        Find a property for a given ID.

        This method should return a Property object
        """
        rows = self._connection.execute("SELECT * FROM properties WHERE id = %s;", [id])
        if rows:
            row = rows[0]
            property = Property(
                row["id"],
                row["name"],
                row["price_per_night"],
                row["description"],
                row["location"],
                row["image_url"],
                row["user_id"],
                row.get("bedrooms", 1),
                row.get("bathrooms", 1),
                row.get("max_guests", 2),
            )
            return property
        return None

    def find_by_user(self, user_id) -> object | None:
        """
        Find properties listed by a particular user
        for the purposes of viewing a user's own listings and eventually others.

        This method should return a list of property objects.
        """
        rows = self._connection.execute(
            "SELECT properties.id AS property_id, properties.name, properties.price_per_night, properties.description, properties.location, properties.image_url, properties.user_id, properties.bedrooms, properties.bathrooms, properties.max_guests FROM users JOIN properties ON properties.user_id = users.id WHERE users.id= %s;",
            [user_id],
        )
        properties = []
        for row in rows:
            property = Property(
                row["property_id"],
                row["name"],
                row["price_per_night"],
                row["description"],
                row["location"],
                row["image_url"],
                row["user_id"],
                row.get("bedrooms", 1),
                row.get("bathrooms", 1),
                row.get("max_guests", 2),
            )
            properties.append(property)
        return properties

    def add(self, property: object) -> object:
        """Adds a single property to the database."""
        rows = self._connection.execute(
            "INSERT INTO properties (name, price_per_night, description, location, image_url, user_id, bedrooms, bathrooms, max_guests) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id;",
            [
                property.name,
                property.price_per_night,
                property.description,
                property.location,
                property.image_url,
                property.user_id,
                property.bedrooms,
                property.bathrooms,
                property.max_guests,
            ],
        )
        row = rows[0]
        listing = row["id"]
        return listing

    def validate_name(self, property) -> bool:
        """
        Checks that the property name is valid.

        Valid names should only contain Alphanumeric characters and dashes
        """
        NAME_REGEX = re.compile(r"^[\w\-\ ]+$")
        name = property.name.strip()
        if NAME_REGEX.fullmatch(name):
            return True
        return False

    def validate_image_url(self, property) -> bool:
        """
        Check that image urls are formatted correctly.

        Only valid URLs should be added to the database.
        """
        URL_REGEX = re.compile(r"/(https?:\/\/.*\.(?:png|jpg|avif|webp|jpeg))/i")
        image_url = property.image_url
        if URL_REGEX.fullmatch(image_url):
            return True
        return False

    def validate_price(self, property) -> bool:
        """Validate that the price is a float above 0."""
        price = property.price_per_night
        if isinstance(price, (int, float)) and price > 0:
            return True
        return False
