class student:
    def __init__(self,name,branch,x,y,z):
        self.name=name
        self.branch=branch
        self.x=x
        self.y=y
        self.z=z
    def display(self):
        print(self.name,self.branch,self.x,self.y,self.z)
        print(self.x/3+self.y/3+self.z/3)
std1=student("adada","ee",10,10,10)
std1.display()