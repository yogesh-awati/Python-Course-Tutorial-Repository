

class car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model


    def full(self):
       return f"{self.brand} {self.model}" 
           


class electriccar(car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size=battery_size


a =car("toyota","Forchuner")
print(a.brand)
print(a.model)
print(a.full())

b= electriccar("suzuki","ertiga",20000)
print(b.model,b.battery_size,b.brand)
print(b.full())