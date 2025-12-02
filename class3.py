class Student:
    def set_data(self,name,grade):
        self.name=name
        self.grade=grade
    def get_data(self):
        print(self.name+self.grade)
name=input()
grade=input()
obj1=Student()
obj1.set_data(name,grade)
obj1.get_data