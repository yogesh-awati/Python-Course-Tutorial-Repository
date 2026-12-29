

class car:
    def __init__(self,brand,model):
        self.__brand=brand
        self.model=model
   
  
    def get_full(self):
        return(f"the the brand name is {self.__brand} !!!!")

    @ set_b.setter
    def set_b(self,new_brand):
        self.__brand=new_brand
        return(print(f"the new brand value is {new_brand}!!!!"))

   
           


class electriccar(car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size=battery_size


a =car("toyota","Forchuner")
print(a.get_full())    # this is for the getter

a.set_b("kia")    # thuis is for the setter

