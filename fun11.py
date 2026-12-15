
'''
#)withought para
def avg():
     a =int(input("enter the number :"))
     b =int(input("enter the number :"))
     c =int(input("enter the number :"))

     avg = (a+b+c)/3
     print("avg of given three numbers are  :",avg)

avg()





#) using the para


def avg(a,b,c):
     avg = (a+b+c)/3
     print("avg of given three numbers are  :",avg)
     return avg

a =int(input("enter the number :"))
b =int(input("enter the number :"))
c =int(input("enter the number :"))
av=avg(a,b,c)

print("average :",av)










#)deafault value

def avg(a,b,c=100):
     avg = (a+b+c)/3
     print("avg of given three numbers are  :",avg)
     return avg

a =int(input("enter the number :"))
b =int(input("enter the number :"))
#c =int(input("enter the number :"))
av=avg(a,b)

print("average :",av)













#)recurrssive

def fact(n):
    if(n==1 or n==0):
     return 1
    return n*fact(n-1)




n=int(input("enter the number :"))
a=fact(n)
print(f"the factorial of the number is : {a}")









#01)

def great(a,b,c):
    if(a==b==c):
        print("all are same")
        
    if(a>b and a>c):
        print("a is big")

    elif(b>a and b>c):
        print("b is big")
    elif(c>a and c>b):
        print("c is big")
    else:
        print("enter valid no.")     


a =int(input("enter the number :"))
b =int(input("enter the number :"))
c =int(input("enter the number :"))
great(a,b,c)             








def sum(n):
    if(n==0):
        return print("enter the valid no.")
    return n+sum(n-1)

n =int (input("enter the no.   :"))
a =sum(n)
print(a)



'''



#*****

def star(n):
    if(n==0):
        return
    print("*" * n)
    star(n-1)

star(100)    