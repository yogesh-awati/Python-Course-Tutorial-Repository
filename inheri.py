

# inheritance

class employee:
    company="tcs"
    salary=1000
    def show(self):
        print(f"the name is {self.company} and the salary is {self.salary}")
    

    def a(self):
        print("hellow")   



'''
class programmer:
    company="ctrls" 
    salary=20000
    def show(self): 
        print(f"the name is {self.company} and the salary is {self.salary}")

    def shwo_sal(self):
       print("hello")




'''
class programmer(employee):
    company="ctrls"
    salary=20000

    def shwo_sal(self):
       print("hello")



# b=employee()
# b.show()  

c=programmer()
c.show()
c.shwo_sal()
#print(employee.company,programmer.company)
