class Booking:
    def __init__(self, start_date, end_date, property_id):
        self.start_date = start_date
        self.end_date = end_date
        self.property_id = property_id
        self.status = 'pending'

    def __repr__(self):
        return f'Booking({self.start_date}, {self.end_date}, {self.property_id})'
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    