class base:
    def __init__(self):
        self.__a = "Greeksforgreek"
        self.__b = "Greeksforgreek"
        
class upp(base):
    def __init__(self):
        
        base.__init__(self)
        print("calling")
        print(self.__b)
        
obj1= base()
print(obj1.__a)
