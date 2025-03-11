"""File for UserRepository class."""

from lib.user import User

import re

class UserRepository:
    def __init__(self, connection) -> None:
        """Initialises UserRepository class."""
        self._connection = connection

    def get(self) -> list[User] | None:
        """Get all users from the database.

        This method returns a list of user objects"""
        rows = self._connection.execute("SELECT * FROM users;")
        if rows:
            users = []
            for row in rows:
                user = User(row['id'], row['username'], row['email'], row['phone_number'], row['password'])
                users.append(user)
            return users
        else:
            return None

    def find(self, id: int) -> object | None:
        """Find a user for a given ID.

        This method should return a User object"""
        rows = self._connection.execute("SELECT * FROM users WHERE id = %s;", [id])
        if rows:
            row = rows[0]
            user = User(row['id'], row['username'], row['email'], row['phone_number'], row['password'])
            return user
        else:
            return None

    def add(self, user) -> object:
        """Adds a single user to the database."""
        self._connection.execute(
                "INSERT INTO users (username, email, phone_number, password) VALUES (%s, %s, %s, %s) RETURNING id;", [user.username, user.email, user.phone_number, user.password])
        return user

    def validate_password(self, user) -> bool:
        password = user.password
        min_length = 8
        max_length = 100
        if min_length < len(password) < max_length:
            return True
        else:
            return False

    def validate_email(self, user) -> bool:
        EMAIL_REGEX = re.compile(r"[^@]+@[^@]+\.[^@]+")
        
        email= user.email

        if EMAIL_REGEX.fullmatch(email):
            return True
        else:
            return False
    
    def validate_phone_number(self, user) -> bool:
        PHONE_NUMBER_REGEX = re.compile(r"\d{11}")
        
        phone_number= user.phone_number

        if PHONE_NUMBER_REGEX.fullmatch(phone_number):
            return True
        else:
            return False

    def validate_username(self, user) -> bool:
        USERNAME_REGEX = re.compile(r"^[a-zA-Z0-9_]+$")
        username = user.username
        if USERNAME_REGEX.fullmatch(username):
            return True
        else:
            return False
