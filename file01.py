


#File read 

# f = open("file.txt","r")
# data = f.read()
# print(data)
# f.close()






#write
# a = "this is the another content to add"
# f = open("file02.txt","w")
# f.write(a)








#read line


# f =open("file.txt")
# line =f.readlines()
# print(line,type(line))
# f.close()



#) append
# a = " 3)this is the another content to add"
# f = open("file02.txt","a")
# f.write(a)



#) using the with
# with open("file.txt")as f:
#     print(f.read())




#) this replaced by the #########

# word ="this"

# with open("file02.txt") as f:
#           content = f.read()

#           new =content.replace(word,"#####")

       
# with open("file02.txt","w") as f:
#     f.write(new)











#)cheakl the python is present or not

with open("file.txt")as f:
    content =f.read()


if("content"in content ):
    print("it is present")

else:
    print("not present")


