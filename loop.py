#loop  



# print("Hello World")

# for i in range(1, 11):
#     print(i)


''''
number = int(input("enter the number:"))
i=1
for i in range(11):
    print(number*i)


n=int(input("enter the number:"))
l =[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in l:
    print(i*n)    

'''

#01 

# l=["apple", "banana", "grapes", "mango", "orange"  ]

# for i in l:
#     if(i.startswith("a")):
#         print(i)




# n = int(input("enter the number:"))
# i = 1
# while (i <= 10):
#     print(n*i)
#     i += 1


  # prime num ber program
'''  
num = int(input("enter the number:"))
for i in range(2,num+1):
    if (num == 1):
        print("num is not prime number and it is neither composite number   ")
        break   
    if(num ==2):
        print("num is prime number")
        break
    if (num % i == 0):
        print("num is not prime number")
        break
    else:
        print("num is prime number")    
        break
        

'''




'''
num = int(input("enter the number:"))
sum = 0
i = 1
while (i <= num):
    sum = sum + i
    i += 1
print("sum of natural number is:", sum)

 '''


f =1
num = int(input("enter the number:"))   
for i in range(1, num+1):
    f = f*i
print(f"factorial of number {num} is: {f}")

        