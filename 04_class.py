
#01
'''

class Programmer:
    company ="microsoft"

    def __init__(self,name,salary,pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode

a = Programmer("yogesh",900000,416106)
print(a.name)
print(a.company)
print(a.salary)
print(a.pincode)


'''




#02)



class Calculator:

    def __init__(self,n):
         self.n=n

    def square(self):
         print(self.n*self.n)

    def cube(self):
             print(self.n*self.n*self.n)

    def square_root(self):
             print(int(self.n**1/2)) 

    @staticmethod
    def aa()   :
          print("hello")                        

a = Calculator(4)
a.square()
a.cube()
a.square_root()
a.aa()

