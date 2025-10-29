class india:
    def capital(self):
        print("New delhi")
        
    def language(self):
        print("Hindi")
        
    def type(self):
        print("India is a developing country")
        
        
class usa:
    def capital(self):
        print("Washigton, DC")
        
    def language(self):
        print("English")
        
    def type(self):
        print("USA is a developed country")
        
        
obj_ind = india()
obj_usa = usa()

for country in(obj_ind,  obj_usa ):
    country.capital()
    country.language()
    country.type()