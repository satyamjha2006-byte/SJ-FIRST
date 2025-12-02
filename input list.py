list=input("a list")
umbers=[item.strip() for item in list.split(".")]
x=int(input())
y=int(input())
z=int(input())
print(list[x : y : z])