class car:
    def __init__(self, name, max_speed, mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage
        
class bus(car):
    pass

schoolbus= bus("School volvo",180,12)
print("car name:", schoolbus.name, "speed:", schoolbus.max_speed, "Mileage:", schoolbus.mileage)