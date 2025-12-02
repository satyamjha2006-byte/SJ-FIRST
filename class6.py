class car:
    def setname(self,brandname):
        self.brandname=brandname
    def getname(self):
        print(self.brandname)
    def setmodel(self,model):
        self.model=model
        
    def getmodel(self):
        print(self.model)
class accord(car):
     def setname(self,brandname):
        self.brandname=brandname
     def getname(self):
        print(self.brandname)
     def setmodel(self,model):
        self.model=model
        
     def getmodel(self):
        print(self.model)
x=input()
y=input()
car1=accord()
car1.setname(x)
car1.setmodel(y)
car1.getname()
car1.getmodel()