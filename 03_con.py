
class emp():
    id=1
    name="yogesh"
    salary=200000

    def __init__(self):             # this is the dunder method and automatecally calloed
        print("started thye coddee")
    
    def info(self):
        print(self.id)
    
    @staticmethod
    def arr():
        print("helloww")    

a=emp()
a.id=12



print(a.id,a.name,a.salary)    
a.info()
a.arr()
b=emp()

























# using the by pass




'''

class emp():
    id=1
    name="yogesh"
    salary=200000

    def __init__(self,id,name,salary):  
        self.name=name
        self.id=id 
        self.salary=salary
                      # this is the dunder method and automatecally calloed
        print("started thye coddee")
    
    def info(self):
        print(self.id)
    
    @staticmethod
    def arr():
        print("helloww")    


# a=emp()
# a.id=12


# same but diff
a=emp(10,"awati",120000)


print(a.id,a.name,a.salary)    
a.info()
a.arr()


'''