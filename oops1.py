class student:
    def __init__(self,name, reg_no,branch):
        self.name=name
        self.reg_no=reg_no
        self.branch=branch
    def display(self):
        print("name:",self.name,"reg no=",self.reg_no,"branch",self.branch)
obj1= student("dajfa",56,"afnafj")
obj1.display()


        