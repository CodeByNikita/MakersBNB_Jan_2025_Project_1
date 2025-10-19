"""File for BookingRepository class."""

from lib.booking import Booking


class BookingRepository:
    def __init__(self, connection) -> None:
        """Initialises BookingRepository class."""
        self._connection = connection

    def get_all(self) -> list[Booking]:
        """Get all bookings from the database."""
        bookings = []
        rows = self._connection.execute("SELECT * FROM bookings;")
        for row in rows:
            booking = Booking(
                row["id"],
                row["start_date"],
                row["end_date"],
                row["property_id"],
                row["user_id"],
            )
            booking.status = row["status"]
            bookings.append(booking)
        return bookings

    def find_by_user(self, user_id: int) -> list[Booking]:
        """Find all bookings for a specific user."""
        bookings = []
        rows = self._connection.execute(
            "SELECT * FROM bookings WHERE user_id = %s ORDER BY start_date DESC;",
            [user_id],
        )
        for row in rows:
            booking = Booking(
                row["id"],
                row["start_date"],
                row["end_date"],
                row["property_id"],
                row["user_id"],
            )
            booking.status = row["status"]
            bookings.append(booking)
        return bookings

    def add(self, booking: Booking) -> int:
        """Add a new booking to the database."""
        rows = self._connection.execute(
            "INSERT INTO bookings (start_date, end_date, status, property_id, user_id) VALUES (%s, %s, %s, %s, %s) RETURNING id;",
            [
                booking.start_date,
                booking.end_date,
                booking.status,
                booking.property_id,
                booking.user_id,
            ],
        )
        row = rows[0]
        return row["id"]
