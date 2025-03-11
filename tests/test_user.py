from lib.user import User 

"""
User constructs with username, email, phone number, password
"""

def test_user_constructs():
    User = User(1, "Test username", "Test email", '84573248572', "Test password")
    assert User.id == 1
    assert User.username == "Test username"
    assert User.email == "example@email.com"
    assert User.phone_number == '84573248572'
    assert User.password == "Test password"

"""
We can format artists to strings nicely
"""
def test_user_format_nicely():
    user = User(1, "Test username", "example@email.com", '84573248572', "Test password")
    assert str(user) == "User (1, Test username, example@email.com, 84573248572, Test password)"

"""
We can compare two identical users
And have them be equal
"""

def test_users_are_equal():
    user1 = User(1, "Test username", "example@email.com", '84573248572', "Test password")
    user2 = User(1, "Test username", "example@email.com", '84573248572', "Test password")
    assert user1 == user2