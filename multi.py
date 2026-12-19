

# inheritance

class employee:
    company="tcs"
    salary=1000
    def show(self):
        print(f"the name is {self.company} and the salary is {self.salary}")
    

    def a(self):
        print("hellow")   



class coder:
    lang="python"
    def show1(self):
        print(f"the lang is {self.lang} and sal is ")



class programmer(employee,coder):
    company="ctrls"
    salary=20000
    

    def shwo_sal(self):
       print("hello")



# b=employee()
# b.show()  

c=programmer()
c.shwo_sal()
c.show()
c.show1()
c.a()


print(employee.company,programmer.company)
