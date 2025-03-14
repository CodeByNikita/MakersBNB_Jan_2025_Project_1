class Availability:
    def __init__(self, id, start_date, end_date, property_id):
        if end_date < start_date:
            raise ValueError("End date cannot be before start date")
        
        self.id = id
        self.start_date = start_date
        self.end_date = end_date
        self.property_id = property_id

    def __repr__(self):
        return f'Availability({self.id}, {self.start_date}, {self.end_date}, {self.property_id})'
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    
    