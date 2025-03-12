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
    
    def overlaps(self, other):
    
    # verifies that the property is the same
        if self.property_id != other.property_id:
            return False
        
    # Checks for date range overlap
    # If self starts after other ends or self ends before other starts, there's no overlap
        if self.start_date > other.end_date or self.end_date < other.start_date:
            return False
        
    # Otherwise, there is an overlap
        return True