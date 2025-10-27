class vehical:
    def __init__(vehicaltype):
        print("vehical is a ", vehicaltype)
        
class car(vehical):
    def __init__(self):
        vehical.__init__("car")
        
print(issubclass(car, vehical))
        
    
            
