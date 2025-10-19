class Property:
    def __init__(
        self, id, name, price_per_night, description, location, image_url, user_id, bedrooms=1, bathrooms=1, max_guests=2
    ):
        self.id = id
        self.name = name
        self.price_per_night = price_per_night
        self.description = description
        self.location = location
        self.image_url = image_url
        self.user_id = user_id
        self.bedrooms = bedrooms
        self.bathrooms = bathrooms
        self.max_guests = max_guests

    def __repr__(self):
        return f"Property({self.id}, {self.name}, {self.price_per_night}, {self.description}, {self.location}, {self.image_url}, {self.user_id}, {self.bedrooms}, {self.bathrooms}, {self.max_guests})"

    def __eq__(self, other):
        return self.__dict__ == other.__dict__
