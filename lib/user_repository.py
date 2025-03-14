"""File for UserRepository class."""

import re

from lib.user import User


class UserRepository:
    def __init__(self, connection) -> None:
        """Initialises UserRepository class."""
        self._connection = connection

    def get(self) -> list[User] | None:
        """
        Get all users from the database.

        This method returns a list of user objects
        """
        rows = self._connection.execute("SELECT * FROM users;")
        if rows:
            users = []
            for row in rows:
                user = User(
                    row["id"],
                    row["username"],
                    row["email"],
                    row["phone_number"],
                    row["password"],
                )
                users.append(user)
            return users
        return None

    def find(self, id: int) -> object | None:
        """
        Find a user for a given ID.

        This method should return a User object
        """
        rows = self._connection.execute("SELECT * FROM users WHERE id = %s;", [id])
        if rows:
            row = rows[0]
            user = User(
                row["id"],
                row["username"],
                row["email"],
                row["phone_number"],
                row["password"],
            )
            return user
        return None

    def find_by_name(self, username) -> object | None:
        """
        Find a user for a given name for the purposes of updating or viewing profile details.

        This method should return a user object
        """
        rows = self._connection.execute(
            "SELECT * FROM users WHERE name = %s;",
            [username],
        )
        if rows:
            row = rows[0]
            user = User(
                row["id"],
                row["username"],
                row["email"],
                row["phone_number"],
                row["password"],
            )
            return user
        return None

    def add(self, user) -> object:
        """Adds a single user to the database."""
        if (
            not self.validate(user)
            or self.username_exists(user.username)
            or self.email_exists(user.email)
            or self.phone_number_exists(user.phone_number)
        ):
            return False
        rows = self._connection.execute(
            "INSERT INTO users (username, email, phone_number, password) VALUES (%s, %s, %s, %s) RETURNING id;",
            [user.username, user.email, user.phone_number, user.password],
        )
        return rows[0]

    def update(self, user) -> bool:
        """Updates an existing user in the database."""
        # Validate user data before updating
        if not self.validate(user):
            return False

        rows_updated = self._connection.execute(
            """UPDATE users 
            SET username = %s, email = %s, phone_number = %s, password = %s
            WHERE id = %s;""",
            [user.username, user.email, user.phone_number, user.password, user.id],
        )

        return rows_updated > 0

    def check_user_exists(self, username: str, password: str) -> int | bool:
        """
        Check that a user has input the correct username and password combination when logging in
        """
        rows = self._connection.execute(
            "SELECT id FROM users WHERE users.username = %s AND users.password = %s;",
            [username, password],
        )
        if rows:
            return rows[0]["id"]
        return False

    def validate(self, user) -> bool:
        """
        Validates all user fields.
        Returns True if all validations pass, False otherwise.
        """
        return (
            self._validate_username(user)
            and self._validate_email(user)
            and self._validate_phone_number(user)
            and self._validate_password(user)
        )

    def _validate_password(self, user) -> bool:
        password = user.password
        min_length = 8
        max_length = 100
        if min_length < len(password) < max_length:
            return True
        return False

    def _validate_email(self, user) -> bool:
        EMAIL_REGEX = re.compile(r"[^@]+@[^@]+\.[^@]+")

        email = user.email

        if EMAIL_REGEX.fullmatch(email):
            return True
        return False

    def _validate_phone_number(self, user) -> bool:
        PHONE_NUMBER_REGEX = re.compile(r"\d{11}")

        phone_number = user.phone_number

        if PHONE_NUMBER_REGEX.fullmatch(phone_number):
            return True
        return False

    def _validate_username(self, user) -> bool:
        USERNAME_REGEX = re.compile(r"^[a-zA-Z0-9_]+$")
        username = user.username
        if USERNAME_REGEX.fullmatch(username):
            return True
        return False

    def username_exists(self, username: str) -> bool:
        rows = self._connection.execute(
            "SELECT id FROM users WHERE username = %s;",
            [username],
        )
        return rows

    def email_exists(self, email: str) -> bool:
        """
        Check if an email exists in the database.

        We only want unique emails in the database.
        """
        rows = self._connection.execute(
            "SELECT id FROM users WHERE email = %s;",
            [email],
        )
        return rows

    def phone_number_exists(self, phone_number: str) -> bool:
        """
        Check if an phone_number exists in the database.

        We only want unique phone numbers in the database.
        """
        rows = self._connection.execute(
            "SELECT id FROM users WHERE phone_number = %s;",
            [phone_number],
        )
        return rows
