class emp:
    emp_name="yogesh"     
    emp_id=1
    emp_slary=50000

   
    def info(self):
     print(self.emp_name,self.emp_id)

    
    
    @staticmethod
    def man():
        print("hellow")
a=emp()
a.info()
a.man()
emp.man()
