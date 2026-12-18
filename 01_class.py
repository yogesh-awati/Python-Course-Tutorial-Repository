


class emp:
    name="yogesh"     #this are the class attribute
    id=1
    slary=50000
    div="c"

obj=emp()
print(obj.id,obj.name)
obj.div=100    #instant
print(obj.div)
print(emp.id,emp.name,emp.slary)

rohan =emp()
rohan.div="b"    #this is the instat attribute
print(rohan.div)




'''





class emp:
    emp_name="yogesh"     #this are the class attribute
    emp_id=1
    emp_slary=50000
    div="c"                 #2nd prioraty



rohan =emp()
rohan.div="a"     #)prefer the 1st the instant variable
print(rohan.div,emp.emp_id,emp.emp_slary,emp.emp_name)




'''