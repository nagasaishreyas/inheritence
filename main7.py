class book:
    def __init__(self, name, author, pages):
        self.name = name
        self.author = author
        self.pages = pages
        
    def __len__(self):
        return int(self.pages)
    
    
b = book("harry potter", "J. K. Rowling", "378")
print(len(b))
