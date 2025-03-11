class Property:
    def __init__(self, name, price_per_night, description, location, user_id):
        self.name = name
        self.price_per_night = price_per_night
        self.description = description
        self.location = location
        self.user_id = user_id
        
    def __repr__(self):
        return f'Property({self.name}, {self.price_per_night}, {self.description}, {self.location}, {self.user_id})'
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    