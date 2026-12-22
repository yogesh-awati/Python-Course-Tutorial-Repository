



class car:
    def __init__(self,brand):
        self.brand=brand

    def show(self):
        return(f"tha name is { self.brand}")

    def fuel_type(self):
        return f"disel or petrol"

    
class electric(car):
    def __init__(self,brand):
        self.brand=brand

    def fuel_type(self):
            return f"charge"   



a=car("toyota") 
print(a.show())
print(a.fuel_type())
b=electric("tesala")
print(b.show())


print(b.fuel_type())