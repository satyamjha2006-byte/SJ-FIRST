class Shapes:
	# Write your code here...
	def __init__(self,x,y):
		self.x=x
		self.y=y
	def area_sq(self):
		return self.x*self.x
	def area_tri(self):
		return(self.x*self.y)/2
	def area_cube(self):
		return 6*(self.x*self.x)
	
	
	
	
	
print("1.square")
print("2.triangle")
print("3.cube")
a = int(input())
if a == 1:
	length = int(input())
	print(Shapes(length, 0).area_sq())
elif a == 2:
	length = int(input())
	width = int(input())
	print(Shapes(length, width).area_tri())
elif a == 3:
	length = int(input())
	print(Shapes(length, 0).area_cube())
else:
	print("Invalid")