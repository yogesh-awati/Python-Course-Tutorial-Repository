


#multilevel

class employee:
    a=1
    def __init__(self):
        print("con a")

class coder(employee):
    b=2 
    def __init__(self):
            print("con b")
    

class analyst(coder):
    c=3
    def __init__(self):
            super().__init__()
            print("con c")
    

# a=employee()
# print(a.a) 

# b=coder()
# print(b.b)  
# print(b.a)


c=analyst()
print(c.c)
print(c.b)