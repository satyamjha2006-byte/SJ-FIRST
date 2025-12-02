class manage:
    def __init__(self,name,branch,salary):
        self.name=name
        self.branch=branch
        self.salary=salary
name=input()
branch=input()
department=input()
std1=manage(name,branch,department)
print(std1.name)
print(std1.salary)