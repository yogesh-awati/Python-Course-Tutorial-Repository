

class car:
    def __init__(self,brand,model):
        self.__brand=brand
        self.model=model
    
    def get_full(self):
        return(f"the the brand name is {self.__brand} !!!!")
    def full(self):
       return f"{self.__brand} {self.model}" 
           


class electriccar(car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size=battery_size


a =car("toyota","Forchuner")
#print(a.brand)  # dyyach nasel tr
print(a.get_full())
#print(a.model)
# print(a.full())

# b= electriccar("suzuki","ertiga",20000)
# print(b.model,b.battery_size,b.brand)
# print(b.full())