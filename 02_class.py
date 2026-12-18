class emp:
    emp_name="yogesh"     
    emp_id=1
    emp_slary=50000

    def get_info(self):
        print(f"the name is \n{self.emp_name } and salary is {self.emp_slary}")  


    def man(self):
        print("hellow")

#   harry=emp()
# harry.get_info()   # that is equal to emp.get_info(harry)
a=emp()
a.get_info()
a.man()





