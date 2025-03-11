"""Test file for User repository class.
"""

def test_get_all_users_empty_db(db_connection) -> None:
    """Test getting all users from an empty database.

    Given the database is empty, it should return a value of [].
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    pass

def test_get_all_users(db_connection) -> None:
    """Test getting all users from the database."""
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_add_single_user(db_connection) -> None:
    """Tests adding a single user to the database.

    When one user is added, their information should be accessible via the database
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_add_multiple_users(db_connection) -> None:
    """Test adding multiple users to the database.

    When multiple users are added, their information should be accessible.
    Their information should not be overwritten.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_find_one_user(db_connection) -> None:
    """Test that we can find a user by ID in the database."""
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_valid_username_is_valid(db_connection) -> None:
    """Test that valid usernames are marked as valid and added to the DB.

    Valid usernames should only contain alphanumeric characters and underscores.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_invalid_username_is_invalid(db_connection) -> None:
    """Test that usersnames with invalid characters are invalid.

    Valid usernames should only contain alphanumeric characters and underscores.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_valid_email_is_valid(db_connection) -> None:
    """Test that valid emails are marked as valid and added to the DB.

    Valid emails should be added to the database.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_invalid_email_is_invalid(db_connection) -> None:
    """Test that emails with invalid characters are invalid.

    Invalid email addresses should NOT be added to the DB.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_valid_phonenumber_is_valid(db_connection) -> None:
    """Test that valid phonenumbers are marked as valid and added to the DB."""
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_invalid_phonenumber_is_invalid(db_connection) -> None:
    """Test that invalid phonenumbers are invalid.

    Invalid phone numbers should NOT be added to the database.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_valid_password_is_valid(db_connection) -> None:
    """Test that valid passwords are valid.

    Valid passwords should be added to the database.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

def test_invalid_password_is_invalid(db_connection) -> None:
    """Test that invalid passwords are invalid.

    Invalid passwords should NOT be added to the database.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)

# ADD LATER

def test_update_user(db_connection) -> None:
    """Test updating the info of a single user.

    The new information should overwrite the old information.
    """

def test_update_user_does_not_exist(db_connection) -> None:
    pass

def test_update_other_user(db_connection) -> None:
    pass

def test_delete_user(db_connection) -> None:
    """Test deleting single user.

    When the user is deleted, all of their information should be deleted.
    """

def test_delete_user_does_not_exist(db_connection) -> None:
    """Test deleting single user who does not exist.

    The non-existant user should not be deleted.
    """

def test_delete_other_user(db_connection) -> None:
    """Test that users can not delete other users.

    Logged in users should only be able to delete themselves.
    """
