class vehical:
    def __init__(self, name, max_speed, mailage):
        self.name = name
        self.max_speed = max_speed
        self.mailage = mailage
        
class bus(vehical):
    pass
school_bus = bus("school volvo", 300, 180)
print("vehical name:", school_bus.name, "vehical max spped", school_bus.max_speed, "vehical mailage", school_bus.mailage)