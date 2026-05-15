class parent:
    def __init__(self,name,idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)
class employee(parent):
    def __init__(self,name,idnumber,salary,post):
        self.salary = salary
        self.post = post
        parent.__init__(self,name,idnumber)    
ob =employee("John",234,100000,"GYHU")
ob.display()                