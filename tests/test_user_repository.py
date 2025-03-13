"""Test file for User repository class.
"""

from lib.user import User
from lib.user_repository import UserRepository

def test_get_all_users(db_connection) -> None:
    """Test getting all users from the database."""
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    results = repository.get()
    assert results == [
        User(1, 'user_one', 'user_one@sample.com', '11111111111', 'password111'),
        User(2, 'user_two', 'user_two@sample.com', '22222222222', 'password222'),
        User(3, 'user_three', 'user_three@sample.com', '33333333333', 'password333')
    ]

def test_add_single_user(db_connection) -> None:
    """Tests adding a single user to the database.

    When one user is added, their information should be accessible via the database
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!' )
    repository.add(user_1)
    results = repository.get()
    assert results == [
        User(1, 'user_one', 'user_one@sample.com', '11111111111', 'password111'),
        User(2, 'user_two', 'user_two@sample.com', '22222222222', 'password222'),
        User(3, 'user_three', 'user_three@sample.com', '33333333333', 'password333'),
        User(4, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!')
        ]

def test_add_multiple_users(db_connection) -> None:
    """Test adding multiple users to the database.

    When multiple users are added, their information should be accessible.
    Their information should not be overwritten.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!' )
    user_2 = User(None, 'patsys', 'patsy@example.com', '07000000001', '12345678!' )
    repository.add(user_1)
    repository.add(user_2)
    results = repository.get()
    results == [
        User(1, 'user_one', 'user_one@sample.com', '11111111111', 'password111'),
        User(2, 'user_two', 'user_two@sample.com', '22222222222', 'password222'),
        User(3, 'user_three', 'user_three@sample.com', '33333333333', 'password333'),
        User(4, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!'),
        User(5, 'patsys', 'patsy@example.com', '07000000001', '12345678!')
    ]
def test_find_one_user(db_connection) -> None:
    """Test that we can find a user by ID in the database."""
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(4, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!' )
    repository.add(user_1)
    results = repository.find(4)
    assert results == user_1

def test_valid_username_is_valid(db_connection) -> None:
    """Test that valid usernames are marked as valid and added to the DB.

    Valid usernames should only contain alphanumeric characters and underscores.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!' )
    results = repository._validate_username(user_1)
    assert results == True

def test_invalid_username_is_invalid(db_connection) -> None:
    """Test that usersnames with invalid characters are invalid.

    Valid usernames should only contain alphanumeric characters and underscores.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, '!!!!', 'jacob@example.com', '07000000000', '      ' )
    results = repository._validate_username(user_1)
    assert results == False

def test_valid_email_is_valid(db_connection) -> None:
    """Test that valid emails are marked as valid and added to the DB.

    Valid emails should be added to the database.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!' )
    results = repository._validate_email(user_1)
    assert results == True

def test_invalid_email_is_invalid(db_connection) -> None:
    """Test that emails with invalid characters are invalid.

    Invalid email addresses should NOT be added to the DB.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', '@example.com', '07000000000', 'P4ssw0rd!' )
    results = repository._validate_email(user_1)
    assert results == False

def test_valid_phonenumber_is_valid(db_connection) -> None:
    """Test that valid phonenumbers are marked as valid and added to the DB."""
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!' )
    results = repository._validate_phone_number(user_1)
    assert results == True

def test_invalid_phonenumber_is_invalid(db_connection) -> None:
    """Test that invalid phonenumbers are invalid.

    Invalid phone numbers should NOT be added to the database.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', 'jacob@example.com', '07000000', 'P4ssw0rd!' )
    results = repository._validate_phone_number(user_1)
    assert results == False

def test_valid_password_is_valid(db_connection) -> None:
    """Test that valid passwords are valid.

    Valid passwords should be added to the database.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', 'jacob@example.com', '07000000000', 'P4ssw0rd!' )
    results = repository._validate_password(user_1)
    assert results == True

def test_invalid_password_is_invalid(db_connection) -> None:
    """Test that invalid passwords are invalid.

    Invalid passwords should NOT be added to the database.
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    user_1 = User(None, 'jwilson', 'jacob@example.com', '07000000000', ' ' )
    results = repository._validate_password(user_1)
    assert results == False

def test_check_user_exists_returns_true_for_existing_user(db_connection) -> None:
    """Test that existing user can input username
        and password to log in
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    assert repository.check_user_exists('user_one', 'password111') == True

def test_check_user_exists_returns_false_for_incorrect_password(db_connection) -> None:
    """Test that non-existent user can't login with the correct username
        but incorrect password
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    assert repository.check_user_exists('user_one', 'password11') == False

def test_check_user_exists_returns_false_for_incorrect_username(db_connection) -> None:
    """Test that non-existent user can't login with an incorrect username
        but correct password
    """
    db_connection.seed("seeds/makersbnb.sql")
    repository = UserRepository(db_connection)
    assert repository.check_user_exists('user', 'password111') == False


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

    The non-existent user should not be deleted.
    """

def test_delete_other_user(db_connection) -> None:
    """Test that users can not delete other users.

    Logged in users should only be able to delete themselves.
    """
