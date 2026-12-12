# age = int(input("enter the age:"))

# if (age >= 18):
#     print("you are eligible to vote")

# elif (age < 0):
#     print("you are not born yet")
# else:
#     print("you are not eligible to vote")



# age = int(input("enter the age:"))

# if (age >= 18 and age < 30):
#     print("you are eligible to vote and it is marriageable age")

# elif (age < 0):
#     print("you are not born yet")
# else:
#     print("you are not eligible to vote")



#01
'''
num1 =int(input("enter the number:"))
num2 =int(input("enter the number:"))
num3 =int(input("enter the number:"))
num4 = int(input("enter the number:"))

if (num1 > num2 and num1 > num3 and num1 > num4):
    print("num1 is the greatest number")

elif (num2 > num1 and num2 > num3 and num2 > num4):
    print("num2 is the greatest number")   
elif (num3 > num1 and num3 > num2 and num3 > num4):
    print("num3 is the greatest number")
elif (num4 > num1 and num4 > num2 and num4 > num3):
    print("num4 is the greatest number")
else:
    print("all numbers are equal")       
'''


#2
# 

mark1= int(input("enter the marks:"))
mark2= int(input("enter the marks:"))
mark3= int(input("enter the marks:"))
total = mark1 + mark2 + mark3
percentage = (total/300)*100
print("total marks:", total)
print("percentage:", percentage)
if (mark1 >= 33 and mark2>= 33 and mark3 >= 33 and total >= 40):
    print("student is pass ")
else:
    print("student is fail")

    



#03 
'''
p1 ="aaj hi paise kamaye"
p2 ="free" 
p3 ="click here to win a lottery"
p4 ="you have won a lottery"
p1.expandtabs()
print(len(p1))


message = input("enter the message:")

if (p1 in message or p2 in message or p3 in message or p4 in message):
    print("this is a spam message")

else:
    print("this is not a spam message")

    '''