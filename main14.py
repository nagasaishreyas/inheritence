class convertor:
    def int_to_roman(self, num):
        values = [ 1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        sym = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
        
        roman = " "
        for i in range(len(values)):
            while num >= values[i]:
              roman += sym[i]
              num -= values[i]
        return roman
    
n = int(input("Enter a integer"))
obj = convertor()
print("Roman numeral", obj.int_to_roman(n))
    
                  