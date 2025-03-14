"""File for AvailabilityRepository class."""

import re

from lib.availability import Availability


class AvailabilityRepository:
    def __init__(self, connection) -> None:
        """Initialises AvailabilityRepository class."""
        self._connection = connection

    def get(self) -> list[Availability]:
        """
        Get all availabilities from the database.

        This method returns a list of availability objects
        """
        rows = self._connection.execute("SELECT * FROM availabilities;")

        availabilities = []
        for row in rows:
            availability = Availability(
                row["id"], row["start_date"], row["end_date"], row["property_id"]
            )
            availabilities.append(availability)
        return availabilities

    def add(self, availability: object) -> object:
        """Adds a single availability to the database."""
        self._connection.execute(
            "INSERT INTO availabilities (start_date, end_date, property_id) VALUES (%s, %s, %s) RETURNING id;",
            [availability.start_date, availability.end_date, availability.property_id],
        )
        return availability

    def find(self, id: int) -> object | None:
        """
        Find a availability for a given ID using availability ID.

        This method should return an availability object
        """
        rows = self._connection.execute(
            "SELECT * FROM availabilities WHERE id = %s;", [id]
        )
        if rows:
            row = rows[0]
            availability = Availability(
                row["id"], row["start_date"], row["end_date"], row["property_id"]
            )
            return availability
        return None

    def get_by_property_id(self, property_id: int) -> list:
        # Find all availabilities for a given property ID.

        # This method should return a list of availability objects

        rows = self._connection.execute(
            "SELECT * FROM availabilities WHERE property_id = %s;", [property_id]
        )
        availabilities = []
        for row in rows:
            availability = Availability(
                row["id"], row["start_date"], row["end_date"], row["property_id"]
            )
            availabilities.append(availability)
        return availabilities
