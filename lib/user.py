class User:
    def __init__(self, username, email, phone_number, password):
        self.username = username
        self.email = email
        self.phone_number = phone_number
        self.password = password
    
    def __repr__(self):
        return f'User({self.username}, {self.email}, {self.phone_number}, {self.password})'
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__