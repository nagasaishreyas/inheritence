class statement:
    __school = "fdjkbvhka school"
    
    def __init__(self, name, age):
        self.__name = name
        
        
    def __display(self):
        print("this is private method")
        
std = statement("bill", 28)
print(std.__school)